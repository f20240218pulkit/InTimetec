-- Optional setup for a NEW installation. Your existing tables need no reset.
CREATE DATABASE IF NOT EXISTS library_management;
USE library_management;
CREATE TABLE IF NOT EXISTS Books (
    id INT PRIMARY KEY,
    title VARCHAR(150) NOT NULL,
    author VARCHAR(100) NOT NULL,
    price DECIMAL(10,2) NOT NULL CHECK (price >= 0),
    publisher VARCHAR(100)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS Users (
    id VARCHAR(20) PRIMARY KEY,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('librarian','student') NOT NULL
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS Inventory (
    book_id INT PRIMARY KEY,
    count INT NOT NULL DEFAULT 0 CHECK (count >= 0),
    FOREIGN KEY (book_id) REFERENCES Books(id)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS IssuedBooks (
    book_id INT NOT NULL,
    user_id VARCHAR(20) NOT NULL,
    issued_date DATE NOT NULL,
    PRIMARY KEY (book_id,user_id),
    FOREIGN KEY (book_id) REFERENCES Books(id),
    FOREIGN KEY (user_id) REFERENCES Users(id)
) ENGINE=InnoDB;
SHOW TABLES;
