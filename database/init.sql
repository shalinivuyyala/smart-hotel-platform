CREATE DATABASE IF NOT EXISTS hoteldb;

USE hoteldb;


CREATE TABLE IF NOT EXISTS rooms (

    room_id INT PRIMARY KEY,

    room_type VARCHAR(50) NOT NULL,

    price DECIMAL(10,2) NOT NULL,

    status VARCHAR(20) DEFAULT 'Available'

);


INSERT INTO rooms
(room_id, room_type, price, status)

VALUES

(101, 'Single', 2000.00, 'Available'),

(102, 'Double', 3500.00, 'Available'),

(103, 'Deluxe', 5000.00, 'Available');