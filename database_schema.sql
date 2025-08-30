-- Create the database
CREATE DATABASE IF NOT EXISTS store;
USE store
;

-- Create the items table
CREATE TABLE IF NOT EXISTS items (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    category VARCHAR(100) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    quantity INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Insert some sample data
INSERT INTO items (name, category, price, quantity) VALUES
('Laptop', 'Electronics', 999.99, 10),
('Mouse', 'Electronics', 25.50, 50),
('Notebook', 'Office Supplies', 5.99, 100),
('Pen', 'Office Supplies', 1.25, 200),
('Coffee Mug', 'Kitchen', 12.75, 30),
('Desk Chair', 'Furniture', 199.99, 15);

-- Create indexes for better performance
CREATE INDEX idx_category ON items(category);
CREATE INDEX idx_name ON items(name);
