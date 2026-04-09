# ATM Management System

## Overview
The ATM Management System is a Python desktop application using Tkinter for GUI and PyMySQL for MySQL database connectivity.  
It allows users to perform banking operations such as deposits, withdrawals, transfers, balance enquiries, and mini statements.  
An admin interface is included for managing customer accounts.

---

## Features

### Customer Features
- Deposit Cash
- Withdraw Cash
- Fast Cash (predefined withdrawals)
- Balance Enquiry
- Mini Statement (last 5 transactions)
- Change PIN
- Transfer Funds (within same or different banks)
- Update Contact Number

### Admin Features
- Manage customer accounts
- Secure login for authorized access

---

## Tech Stack
- **Language:** Python 3  
- **GUI:** Tkinter  
- **Database:** MySQL  
- **Database Connector:** PyMySQL  

---

## Database Design

### `customers` Table
CREATE TABLE customers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    card_no VARCHAR(16) NOT NULL UNIQUE,
    name VARCHAR(100) NOT NULL,
    address VARCHAR(225) NOT NULL,
    contact VARCHAR(15) NOT NULL,
    pin VARCHAR(10) NOT NULL,
    balance DECIMAL(10,2) NOT NULL,
    dob DATE NULL
);

### `transactions` Table
CREATE TABLE transactions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    card_no VARCHAR(20),
    type VARCHAR(20),
    amount DECIMAL(10,2),
    date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    receiver_card_no VARCHAR(20) NULL,
    selected_bank VARCHAR(50) NULL,
    FOREIGN KEY (card_no) REFERENCES customers(card_no)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

### `admin` Table
CREATE TABLE admin (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(100) NOT NULL
);

### Setup Instructions
Prerequisites
-Python 3.x installed
-MySQL server installed and running
-Python package: pymysql

### Install required package:
pip install pymysql

### Database Setup
1. Open MySQL or any SQL client.
2. Run the SQL script:
CREATE DATABASE deepika3;
USE deepika3;

### Running the Application
1. Open terminal or IDE
2. Run the main Python script:
python main.py
3. Use admin credentials or customer card info to log in.
