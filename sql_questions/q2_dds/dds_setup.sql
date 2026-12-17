CREATE DATABASE IF NOT EXISTS dds_practice
    CHARACTER SET utf8mb4 COLLATE utf8mb4_bin;

USE dds_practice;

CREATE TABLE DDS (
    make VARCHAR(100) NOT NULL,
    model VARCHAR(255) NOT NULL,
    guid VARCHAR(100) PRIMARY KEY,
    deviceType VARCHAR(100) NOT NULL,
    productNumber VARCHAR(100) NOT NULL,
    dateIntroduced VARCHAR(50) NOT NULL,
    status VARCHAR(50) NOT NULL,
    deviceProductFamily VARCHAR(100) NOT NULL,
    printTechnology VARCHAR(100) NOT NULL,
    region VARCHAR(100) NOT NULL,
    country VARCHAR(100) NOT NULL,
    connNetwork VARCHAR(20) NOT NULL,
    hasWifi VARCHAR(20) NOT NULL,
    width DECIMAL(10,2) NOT NULL,
    depth DECIMAL(10,2) NOT NULL,
    height DECIMAL(10,2) NOT NULL,
    weight DECIMAL(10,2) NOT NULL,
    listPrice DECIMAL(10,2) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_bin;

CREATE TABLE Consumables (
    _id VARCHAR(100) NOT NULL,
    partNumber VARCHAR(100),
    tcoCategory VARCHAR(100) NOT NULL,
    color VARCHAR(100) NOT NULL,
    consumableType VARCHAR(100),
    blackLifePages VARCHAR(100),
    colorLifePages INT NOT NULL,
    listPrice DECIMAL(10,2) NOT NULL,
    streetPrice VARCHAR(150),
    guid VARCHAR(100) NOT NULL,
    record_id INT AUTO_INCREMENT PRIMARY KEY,
    INDEX idx_consumables_guid (guid)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_bin;
