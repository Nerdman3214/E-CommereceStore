-- Seed data for E-Commerce Store
-- Run with: psql "$DATABASE_URL" -f app/seed_data.sql

-- Clear existing data (optional - comment out if you want to keep existing data)
TRUNCATE TABLE products, categories, users RESTART IDENTITY CASCADE;

-- Insert sample users
INSERT INTO users (email, full_name, hashed_password, created_at, updated_at) VALUES
('john.doe@example.com', 'John Doe', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5I2JWqNUMu0f2', NOW(), NOW()),
('jane.smith@example.com', 'Jane Smith', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5I2JWqNUMu0f2', NOW(), NOW()),
('bob.wilson@example.com', 'Bob Wilson', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5I2JWqNUMu0f2', NOW(), NOW());

-- Insert sample categories
INSERT INTO categories (name, description, created_at, updated_at) VALUES
('Electronics', 'Electronic devices and accessories', NOW(), NOW()),
('Clothing', 'Apparel and fashion items', NOW(), NOW()),
('Home & Garden', 'Home improvement and garden supplies', NOW(), NOW()),
('Books', 'Physical and digital books', NOW(), NOW()),
('Sports & Outdoors', 'Sporting goods and outdoor equipment', NOW(), NOW()),
('Toys & Games', 'Toys, games, and hobbies', NOW(), NOW()),
('Food & Beverages', 'Groceries and drinks', NOW(), NOW()),
('Beauty & Health', 'Personal care and health products', NOW(), NOW());

-- Insert sample products
INSERT INTO products (name, description, price, stock, sku, category_id, owner_id, created_at, updated_at) VALUES
-- Electronics
('Wireless Bluetooth Headphones', 'Premium noise-cancelling headphones with 30-hour battery life', 89.99, 45, 'ELEC-WH-001', 1, 1, NOW(), NOW()),
('4K Smart TV 55"', 'Ultra HD Smart TV with HDR and streaming apps', 599.99, 12, 'ELEC-TV-001', 1, 1, NOW(), NOW()),
('Laptop Stand Aluminum', 'Ergonomic laptop stand for better posture', 34.99, 120, 'ELEC-LS-001', 1, 2, NOW(), NOW()),
('USB-C Hub 7-in-1', 'Multi-port USB-C hub with HDMI, USB 3.0, and SD card reader', 45.99, 85, 'ELEC-HUB-001', 1, 2, NOW(), NOW()),
('Wireless Gaming Mouse', 'RGB gaming mouse with 16000 DPI and customizable buttons', 59.99, 67, 'ELEC-MS-001', 1, 1, NOW(), NOW()),

-- Clothing
('Classic Denim Jeans', 'Comfortable slim-fit denim jeans', 49.99, 200, 'CLO-JN-001', 2, 2, NOW(), NOW()),
('Cotton T-Shirt Pack (3)', 'Pack of 3 premium cotton t-shirts in assorted colors', 29.99, 150, 'CLO-TS-001', 2, 2, NOW(), NOW()),
('Winter Puffer Jacket', 'Warm insulated jacket for cold weather', 129.99, 45, 'CLO-JK-001', 2, 3, NOW(), NOW()),
('Running Sneakers', 'Lightweight athletic shoes with cushioned sole', 79.99, 95, 'CLO-SN-001', 2, 3, NOW(), NOW()),
('Leather Belt', 'Genuine leather belt with classic buckle', 24.99, 140, 'CLO-BT-001', 2, 2, NOW(), NOW()),

-- Home & Garden
('LED Desk Lamp', 'Adjustable LED desk lamp with USB charging port', 32.99, 78, 'HOM-LM-001', 3, 1, NOW(), NOW()),
('Indoor Plant Pot Set (3)', 'Ceramic plant pots with drainage holes', 18.99, 160, 'HOM-PT-001', 3, 3, NOW(), NOW()),
('Memory Foam Pillow', 'Ergonomic memory foam pillow for better sleep', 39.99, 95, 'HOM-PL-001', 3, 1, NOW(), NOW()),
('Kitchen Knife Set', '6-piece professional chef knife set with wooden block', 89.99, 34, 'HOM-KN-001', 3, 2, NOW(), NOW()),
('Wall Clock Modern', 'Silent quartz wall clock with minimalist design', 27.99, 110, 'HOM-CK-001', 3, 3, NOW(), NOW()),

-- Books
('The Art of Programming', 'Complete guide to software development best practices', 44.99, 65, 'BOO-PR-001', 4, 1, NOW(), NOW()),
('Cooking Masterclass', 'Professional cooking techniques and recipes', 32.99, 88, 'BOO-CK-001', 4, 2, NOW(), NOW()),
('Mindfulness & Meditation', 'Practical guide to daily mindfulness practice', 19.99, 145, 'BOO-MD-001', 4, 1, NOW(), NOW()),
('Science Fiction Anthology', 'Collection of award-winning sci-fi short stories', 24.99, 72, 'BOO-SF-001', 4, 2, NOW(), NOW()),

-- Sports & Outdoors
('Yoga Mat Premium', 'Non-slip yoga mat with carrying strap', 29.99, 125, 'SPO-YG-001', 5, 3, NOW(), NOW()),
('Camping Tent 4-Person', 'Waterproof family tent with easy setup', 159.99, 28, 'SPO-TN-001', 5, 3, NOW(), NOW()),
('Resistance Bands Set', 'Set of 5 resistance bands with different strengths', 22.99, 156, 'SPO-RB-001', 5, 1, NOW(), NOW()),
('Water Bottle Insulated', 'Stainless steel water bottle keeps drinks cold 24hrs', 19.99, 200, 'SPO-WB-001', 5, 2, NOW(), NOW()),
('Bicycle Helmet', 'Safety-certified helmet with adjustable fit', 44.99, 67, 'SPO-HM-001', 5, 3, NOW(), NOW()),

-- Toys & Games
('Building Blocks Set', '500-piece creative building blocks for kids', 34.99, 89, 'TOY-BK-001', 6, 2, NOW(), NOW()),
('Board Game Strategy', 'Award-winning family board game for 2-6 players', 39.99, 54, 'TOY-BG-001', 6, 1, NOW(), NOW()),
('RC Car Off-Road', 'Remote control car with rechargeable battery', 69.99, 43, 'TOY-RC-001', 6, 3, NOW(), NOW()),
('Puzzle 1000 Pieces', 'Beautiful landscape jigsaw puzzle', 16.99, 98, 'TOY-PZ-001', 6, 2, NOW(), NOW()),

-- Food & Beverages
('Organic Green Tea', 'Premium organic green tea leaves (100g)', 12.99, 230, 'FOO-GT-001', 7, 1, NOW(), NOW()),
('Dark Chocolate Bar', 'Single-origin 85% dark chocolate', 4.99, 340, 'FOO-CH-001', 7, 1, NOW(), NOW()),
('Protein Powder Vanilla', 'Whey protein isolate 2lb container', 39.99, 76, 'FOO-PP-001', 7, 2, NOW(), NOW()),
('Coffee Beans Arabica', 'Freshly roasted arabica coffee beans (1lb)', 18.99, 165, 'FOO-CF-001', 7, 3, NOW(), NOW()),

-- Beauty & Health
('Natural Face Cream', 'Organic moisturizing face cream with SPF', 24.99, 134, 'BEA-FC-001', 8, 2, NOW(), NOW()),
('Essential Oils Set', 'Set of 6 pure essential oils for aromatherapy', 29.99, 98, 'BEA-EO-001', 8, 3, NOW(), NOW()),
('Electric Toothbrush', 'Rechargeable sonic toothbrush with 3 modes', 49.99, 87, 'BEA-TB-001', 8, 1, NOW(), NOW()),
('Vitamin C Serum', 'Anti-aging vitamin C serum for face', 19.99, 156, 'BEA-VS-001', 8, 2, NOW(), NOW()),
('Bamboo Hairbrush', 'Eco-friendly bamboo paddle brush', 14.99, 178, 'BEA-HB-001', 8, 3, NOW(), NOW());

-- Display summary
SELECT 'Data seeded successfully!' AS status;
SELECT COUNT(*) AS total_users FROM users;
SELECT COUNT(*) AS total_categories FROM categories;
SELECT COUNT(*) AS total_products FROM products;
