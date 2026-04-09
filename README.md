##ATM Management System

Overview

The ATM Management System is a Python-based desktop application developed using Tkinter for the GUI and PyMySQL for database connectivity. It allows users to perform banking operations such as depositing cash, withdrawing cash, transferring funds, viewing mini statements, balance enquiries, changing PINs, and updating contact information. The system also includes an admin interface for managing users.

This project demonstrates basic banking operations, secure authentication, and transaction handling using a MySQL database.

Features
Customer Features
Deposit Cash: Allows a customer to deposit money into their account.
Withdraw Cash: Customers can withdraw money, with checks for insufficient balance.
Fast Cash: Quick withdrawal options for predefined amounts.
Balance Enquiry: View the current balance of the account.
Mini Statement: Display the last 5 transactions.
Change PIN: Securely update the account PIN.
Transfer Funds: Transfer money between accounts, with support for multiple banks.
Update Contact: Modify account contact number after verification.
Admin Features
User Management: Admin can manage customer accounts.
Secure Login: Only authorized admin users can access admin functionalities.
Tech Stack
Programming Language: Python 3
GUI: Tkinter
Database: MySQL
Database Connector: PyMySQL
Database Design
customers Table

Stores customer details.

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
transactions Table

Stores all transactions linked to customer accounts.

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
admin Table

Stores admin credentials.

CREATE TABLE admin (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(100) NOT NULL
);
Setup Instructions
Prerequisites
Python 3.x installed on your system.
MySQL server installed and running.
Python packages: pymysql

Install required Python packages:

pip install pymysql
Database Setup
Open MySQL or any SQL client.
Run the SQL script provided in the database.sql file:
CREATE DATABASE deepika3;
USE deepika3;
-- Create customers, admin, transactions tables
Optionally, insert sample data into customers and admin for testing.
Running the Application
Open your terminal or IDE.
Run the Python script main.py (or your main Tkinter file):
python main.py
The login page will appear. Use the admin credentials or customer card info to log in.
File Structure
ATM-Management-System/
│
├── main.py               # Main Tkinter GUI application
├── database.sql          # SQL script to create database and tables
├── admin_module.py       # Optional: Admin functionalities
├── customer_module.py    # Optional: Customer functionalities
├── README.md             # Project documentation
└── requirements.txt      # Python dependencies
Notes
Ensure MySQL server is running before launching the application.
The system uses card_no as the primary identifier for customer transactions.
PINs are stored as plain text for simplicity; for real applications, always use hashed passwords.
Transactions are recorded with timestamps and support both deposits, withdrawals, and transfers.
