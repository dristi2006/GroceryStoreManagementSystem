
DROP DATABASE IF EXISTS grocery_store;  
CREATE DATABASE grocery_store;


\c grocery_store;

DROP TABLE IF EXISTS inventory; 
CREATE TABLE inventory (
    product_id SERIAL PRIMARY KEY,
    product_name VARCHAR(100),
    category VARCHAR(50),
    brand VARCHAR(50),
    price NUMERIC(10, 2),
    stock_quantity INT,
    supplier VARCHAR(100),
    expiry_date DATE,
    discount NUMERIC(5, 2),
    location VARCHAR(100)
);


DROP TABLE IF EXISTS sales; 
CREATE TABLE sales (
    sale_id SERIAL PRIMARY KEY,
    product_id INT REFERENCES inventory(product_id),
    quantity INT,
    sale_date DATE,
    customer_name VARCHAR(100),
    customer_id VARCHAR(50) 
);

ALTER TABLE inventory ALTER COLUMN product_id TYPE INTEGER USING product_id::integer;




\d inventory;


\d sales;
