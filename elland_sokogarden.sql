-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: localhost
-- Generation Time: Apr 08, 2026 at 03:33 PM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.1.25

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `elland_sokogarden`
--

-- --------------------------------------------------------

--
-- Table structure for table `product_details`
--

CREATE TABLE `product_details` (
  `product_id` int(11) NOT NULL,
  `product_name` varchar(255) NOT NULL,
  `product_description` text DEFAULT NULL,
  `product_cost` int(11) DEFAULT NULL,
  `product_photo` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `product_details`
--

INSERT INTO `product_details` (`product_id`, `product_name`, `product_description`, `product_cost`, `product_photo`) VALUES
(2, 'itel', 'Brand new phone', 12000, 'phone1.jpg'),
(3, 'Gloves', 'pink and fluffy', 800, 'bath1.jpg'),
(4, 'Kettle', 'water heater', 800, 'alionskettle.jpg'),
(5, 'Bedding', 'white and warm', 7000, 'bed3.jpg'),
(6, 'Jewelery', 'gold,diamond', 100000, 'appl2.jpg'),
(7, 'Smart TV', '75 inch TV', 80000, 'screen1.jpg'),
(8, 'Toothbrush', 'small, soft bristles', 100, 'appl4.jpg'),
(9, 'Pillow', 'white pillow', 1000, 'bed10.jpg'),
(10, 'Cooker', 'four burner cooker', 65000, 'cooker.jpg'),
(11, 'Iron box', 'black iron box', 950, 'appl3.jpg');

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `user_id` int(11) NOT NULL,
  `username` varchar(50) NOT NULL,
  `password` varchar(50) NOT NULL,
  `email` varchar(50) NOT NULL,
  `phone` varchar(50) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`user_id`, `username`, `password`, `email`, `phone`) VALUES
(1, 'Joseph Karanja', '1234', 'karanjaj@gmail.com', '0712345678'),
(6, 'James Otieno', '5678', 'otieno@gmail.com', '0723456789'),
(8, 'Samuel Muchasi', '2423', 'muchasi@gmail.com', '0745678901'),
(9, 'Joy Lilian', '2373', 'lilian@gmail.com', '0767890123'),
(10, 'Claire Bujedele', '6789', 'claire@gmail.com', '0778901234'),
(11, 'Yvonne Mutiso', '8901', 'mutiso@gmail.com', '0789012345'),
(12, 'Charles Boss', '6543', 'bossy@gmail.com', '0723145679'),
(13, 'Scott McTominay', '6893', 'scott@gmail.com', '0716742344'),
(14, 'Leora Mwikali', '6443', 'mwikali34@gmail.com', '0734561267'),
(15, 'Timothy Okech', '5623', 'okech@gmail.com', '0734678901');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `product_details`
--
ALTER TABLE `product_details`
  ADD PRIMARY KEY (`product_id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`user_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `product_details`
--
ALTER TABLE `product_details`
  MODIFY `product_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=13;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `user_id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=16;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
