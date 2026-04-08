from flask import Flask, request, jsonify
from werkzeug.utils import secure_filename
import pymysql
import os
import requests
import datetime
import base64
from requests.auth import HTTPBasicAuth

# create the app 
app = Flask(__name__)

# create a variable to store the folder name where image files will be stored
app.config['UPLOAD_FOLDER'] = os.path.join(app.root_path, 'static', 'images')
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16 MB upload limit


def missing_fields(source, fields):
    return [field for field in fields if not source.get(field)]


# using the decorator define the api url/ endpoint 
@app.route("/api/test", methods = ['GET'])
def test():
    text = {"message" : "Success your API works fine"}
    print(text)
    return text

# signup api
@app.route("/api/signup", methods = ['POST'])
def signup():
    required = ['username', 'email', 'password', 'phone']
    missing = missing_fields(request.form, required)
    if missing:
        return jsonify({'error': 'Missing fields', 'fields': missing}), 400

    username = request.form['username']
    email = request.form['email']
    password = request.form['password']
    phone = request.form['phone']

    # connect the database 
    connection = pymysql.connect(host= "localhost", user= "root", password= '', database="elland_sokogarden")

    # inserting the data into the database 
    # connect to the database 
    cursor = connection.cursor()
    cursor.execute("INSERT INTO users(username,email,password,phone) VALUES (%s,%s, %s, %s)",(username, email, password, phone))

    # save the changes in the database
    connection.commit()
    connection.close()

    # return the success message 
    return jsonify({
        "success message" : "Thank you for joining"
    })


# signin api
@app.route("/api/signin",methods = ['POST'])
def signin():
    required = ['email', 'password']
    missing = missing_fields(request.form, required)
    if missing:
        return jsonify({'error': 'Missing fields', 'fields': missing}), 400

    email = request.form['email']
    password = request.form['password']
    # connect to database
    connection = pymysql.connect(host = 'localhost', user = 'root',password ='',database ='elland_sokogarden')

    cursor = connection.cursor()
    sql = "SELECT * FROM users WHERE email = %s AND password = %s"

    # prepare the data to be replaced on the placeholders
    data = (email, password)

    # cursor to execute the command and provide the data for the placeholders
    cursor.execute(sql, data)
    
    # check the number of rows returned or found after execution 
    count = cursor.rowcount

    if count == 0:
        connection.close()
        return jsonify({
            'message' : 'Login Failed'
        }) 
    else:
        # fetch user details from the cursor
        user = cursor.fetchone()
        connection.close()
        return jsonify({
            'message' : 'Login Success',
            'user' : user
        })
    
# add product api
# define the route/ endpoint
@app.route("/api/add_product", methods = ['POST'])
# create the function to help add products
def add_product():
    # check the method
    if request.method == 'POST':
        # fill the form
        product_name = request.form['product_name']
        product_description = request.form['product_description']
        product_cost = request.form['product_cost']
        # product_photo = request.form['product_photo']

        # extract the image from the form 
        photo = request.files.get('product_photo')
        if not photo or photo.filename == '':
            return jsonify({'error': 'Missing product_photo file'}), 400

        #extract only the safe filename of the image
        filename = secure_filename(photo.filename)

        # specify where the image will be saved(static/images)
        photo_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)

        # save the photo in the folder
        photo.save(photo_path)


        # connect the database
        connection = pymysql.connect(host='localhost', user='root', password='', database='elland_sokogarden')
        # initiate the database and run the sql query to insert the data
        cursor = connection.cursor()
        cursor.execute("INSERT INTO product_details(product_name, product_description,product_cost, product_photo) VALUES (%s, %s, %s, %s)", (product_name, product_description, product_cost, filename))

        # save the data in the database
        connection.commit()
        connection.close()

        # return the message to indicate the data was saved
        return jsonify({
            'success' : "Product has been added successfully"
        })

#Get products api
@app.route('/api/get_product', methods = ['GET'])
def get_products_details():
    
    # connect to the database 
    connection = pymysql.connect(host = 'localhost', user = 'root', password = '', database = 'elland_sokogarden')

    # create a variable called cursor to fetch products from a table called product_details 
    cursor = connection.cursor()
    cursor.execute ('SELECT * FROM product_details')

    # variable to store the return results 
    product_details = cursor.fetchall()

    # close the database connection 
    connection.close()

    # return the fetched product details 
    return jsonify(product_details)
    
# Mpesa Payment Route/Endpoint 

@app.route('/api/mpesa_payment', methods=['POST'])
def mpesa_payment():
    required = ['amount', 'phone']
    missing = missing_fields(request.form, required)
    if missing:
        return jsonify({'error': 'Missing fields', 'fields': missing}), 400

    amount = request.form['amount']
    phone = request.form['phone']
    # GENERATING THE ACCESS TOKEN
    # create an account on safaricom daraja
    consumer_key = "GTWADFxIpUfDoNikNGqq1C3023evM6UH"
    consumer_secret = "amFbAoUByPV2rM5A"

    api_URL = "https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials"  # AUTH URL
    r = requests.get(api_URL, auth=HTTPBasicAuth(consumer_key, consumer_secret))

    data = r.json()
    access_token = "Bearer" + ' ' + data['access_token']

    #  GETTING THE PASSWORD
    timestamp = datetime.datetime.today().strftime('%Y%m%d%H%M%S')
    passkey = 'bfb279f9aa9bdbcf158e97dd71a467cd2e0c893059b10f78e6b72ada1ed2c919'
    business_short_code = "174379"
    data = business_short_code + passkey + timestamp
    encoded = base64.b64encode(data.encode())
    password = encoded.decode('utf-8')

    # BODY OR PAYLOAD
    payload = {
        "BusinessShortCode": "174379",
        "Password": "{}".format(password),
        "Timestamp": "{}".format(timestamp),
        "TransactionType": "CustomerPayBillOnline",
        "Amount": amount, #use 1 when testing 
        "PartyA": phone,  # change to your number
        "PartyB": "174379",
        "PhoneNumber": phone,
        "CallBackURL": "https://modcom.co.ke/api/confirmation.php",
        "AccountReference": "account",
        "TransactionDesc": "account"
    }

    # POPULAING THE HTTP HEADER
    headers = {
        "Authorization": access_token,
        "Content-Type": "application/json"
    }

    url = "https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest"  # C2B URL

    response = requests.post(url, json=payload, headers=headers)
    print(response.text)
    return jsonify({"message": "Please Complete Payment in Your Phone and we will deliver in minutes"})
# run my app
if __name__=='__main__':
    app.run(debug=True)
