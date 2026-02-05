#!/usr/bin/env python3
"""
Seed script to populate the database with sample data.
Run: python app/seed_db.py
"""

import os
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.model import Base, User, Category, Product, engine, SessionLocal
from app.security import hash_password
from datetime import datetime


def seed_database():
    """Populate database with sample data"""
    
    # Create tables if they don't exist
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        # Clear existing data (optional)
        print("Clearing existing data...")
        db.query(Product).delete()
        db.query(Category).delete()
        db.query(User).delete()
        db.commit()
        
        # Create users
        print("Creating users...")
        users = [
            User(
                email='john.doe@example.com',
                full_name='John Doe',
                hashed_password=hash_password('password123')
            ),
            User(
                email='jane.smith@example.com',
                full_name='Jane Smith',
                hashed_password=hash_password('password123')
            ),
            User(
                email='bob.wilson@example.com',
                full_name='Bob Wilson',
                hashed_password=hash_password('password123')
            )
        ]
        
        db.add_all(users)
        db.commit()
        
        # Refresh to get IDs
        for user in users:
            db.refresh(user)
        
        # Create categories
        print("Creating categories...")
        categories_data = [
            ('Electronics', 'Electronic devices and accessories'),
            ('Clothing', 'Apparel and fashion items'),
            ('Home & Garden', 'Home improvement and garden supplies'),
            ('Books', 'Physical and digital books'),
            ('Sports & Outdoors', 'Sporting goods and outdoor equipment'),
            ('Toys & Games', 'Toys, games, and hobbies'),
            ('Food & Beverages', 'Groceries and drinks'),
            ('Beauty & Health', 'Personal care and health products')
        ]
        
        categories = [
            Category(name=name, description=desc)
            for name, desc in categories_data
        ]
        
        db.add_all(categories)
        db.commit()
        
        # Refresh to get IDs
        for cat in categories:
            db.refresh(cat)
        
        # Create products
        print("Creating products...")
        products_data = [
            # Electronics (category 0, users 0 & 1)
            ('Wireless Bluetooth Headphones', 'Premium noise-cancelling headphones with 30-hour battery life', 89.99, 45, 'ELEC-WH-001', 0, 0),
            ('4K Smart TV 55"', 'Ultra HD Smart TV with HDR and streaming apps', 599.99, 12, 'ELEC-TV-001', 0, 0),
            ('Laptop Stand Aluminum', 'Ergonomic laptop stand for better posture', 34.99, 120, 'ELEC-LS-001', 0, 1),
            ('USB-C Hub 7-in-1', 'Multi-port USB-C hub with HDMI, USB 3.0, and SD card reader', 45.99, 85, 'ELEC-HUB-001', 0, 1),
            ('Wireless Gaming Mouse', 'RGB gaming mouse with 16000 DPI and customizable buttons', 59.99, 67, 'ELEC-MS-001', 0, 0),
            
            # Clothing (category 1, users 1 & 2)
            ('Classic Denim Jeans', 'Comfortable slim-fit denim jeans', 49.99, 200, 'CLO-JN-001', 1, 1),
            ('Cotton T-Shirt Pack (3)', 'Pack of 3 premium cotton t-shirts in assorted colors', 29.99, 150, 'CLO-TS-001', 1, 1),
            ('Winter Puffer Jacket', 'Warm insulated jacket for cold weather', 129.99, 45, 'CLO-JK-001', 1, 2),
            ('Running Sneakers', 'Lightweight athletic shoes with cushioned sole', 79.99, 95, 'CLO-SN-001', 1, 2),
            ('Leather Belt', 'Genuine leather belt with classic buckle', 24.99, 140, 'CLO-BT-001', 1, 1),
            
            # Home & Garden (category 2, users 0, 1, 2)
            ('LED Desk Lamp', 'Adjustable LED desk lamp with USB charging port', 32.99, 78, 'HOM-LM-001', 2, 0),
            ('Indoor Plant Pot Set (3)', 'Ceramic plant pots with drainage holes', 18.99, 160, 'HOM-PT-001', 2, 2),
            ('Memory Foam Pillow', 'Ergonomic memory foam pillow for better sleep', 39.99, 95, 'HOM-PL-001', 2, 0),
            ('Kitchen Knife Set', '6-piece professional chef knife set with wooden block', 89.99, 34, 'HOM-KN-001', 2, 1),
            ('Wall Clock Modern', 'Silent quartz wall clock with minimalist design', 27.99, 110, 'HOM-CK-001', 2, 2),
            
            # Books (category 3, users 0 & 1)
            ('The Art of Programming', 'Complete guide to software development best practices', 44.99, 65, 'BOO-PR-001', 3, 0),
            ('Cooking Masterclass', 'Professional cooking techniques and recipes', 32.99, 88, 'BOO-CK-001', 3, 1),
            ('Mindfulness & Meditation', 'Practical guide to daily mindfulness practice', 19.99, 145, 'BOO-MD-001', 3, 0),
            ('Science Fiction Anthology', 'Collection of award-winning sci-fi short stories', 24.99, 72, 'BOO-SF-001', 3, 1),
            
            # Sports & Outdoors (category 4, users 0, 1, 2)
            ('Yoga Mat Premium', 'Non-slip yoga mat with carrying strap', 29.99, 125, 'SPO-YG-001', 4, 2),
            ('Camping Tent 4-Person', 'Waterproof family tent with easy setup', 159.99, 28, 'SPO-TN-001', 4, 2),
            ('Resistance Bands Set', 'Set of 5 resistance bands with different strengths', 22.99, 156, 'SPO-RB-001', 4, 0),
            ('Water Bottle Insulated', 'Stainless steel water bottle keeps drinks cold 24hrs', 19.99, 200, 'SPO-WB-001', 4, 1),
            ('Bicycle Helmet', 'Safety-certified helmet with adjustable fit', 44.99, 67, 'SPO-HM-001', 4, 2),
            
            # Toys & Games (category 5, users 0, 1, 2)
            ('Building Blocks Set', '500-piece creative building blocks for kids', 34.99, 89, 'TOY-BK-001', 5, 1),
            ('Board Game Strategy', 'Award-winning family board game for 2-6 players', 39.99, 54, 'TOY-BG-001', 5, 0),
            ('RC Car Off-Road', 'Remote control car with rechargeable battery', 69.99, 43, 'TOY-RC-001', 5, 2),
            ('Puzzle 1000 Pieces', 'Beautiful landscape jigsaw puzzle', 16.99, 98, 'TOY-PZ-001', 5, 1),
            
            # Food & Beverages (category 6, users 0, 1, 2)
            ('Organic Green Tea', 'Premium organic green tea leaves (100g)', 12.99, 230, 'FOO-GT-001', 6, 0),
            ('Dark Chocolate Bar', 'Single-origin 85% dark chocolate', 4.99, 340, 'FOO-CH-001', 6, 0),
            ('Protein Powder Vanilla', 'Whey protein isolate 2lb container', 39.99, 76, 'FOO-PP-001', 6, 1),
            ('Coffee Beans Arabica', 'Freshly roasted arabica coffee beans (1lb)', 18.99, 165, 'FOO-CF-001', 6, 2),
            
            # Beauty & Health (category 7, users 1 & 2)
            ('Natural Face Cream', 'Organic moisturizing face cream with SPF', 24.99, 134, 'BEA-FC-001', 7, 1),
            ('Essential Oils Set', 'Set of 6 pure essential oils for aromatherapy', 29.99, 98, 'BEA-EO-001', 7, 2),
            ('Electric Toothbrush', 'Rechargeable sonic toothbrush with 3 modes', 49.99, 87, 'BEA-TB-001', 7, 0),
            ('Vitamin C Serum', 'Anti-aging vitamin C serum for face', 19.99, 156, 'BEA-VS-001', 7, 1),
            ('Bamboo Hairbrush', 'Eco-friendly bamboo paddle brush', 14.99, 178, 'BEA-HB-001', 7, 2)
        ]
        
        products = []
        for name, desc, price, stock, sku, cat_idx, user_idx in products_data:
            product = Product(
                name=name,
                description=desc,
                price=price,
                stock=stock,
                sku=sku,
                category_id=categories[cat_idx].id,
                owner_id=users[user_idx].id
            )
            products.append(product)
        
        db.add_all(products)
        db.commit()
        
        print(f"\n✅ Database seeded successfully!")
        print(f"   - Created {len(users)} users")
        print(f"   - Created {len(categories)} categories")
        print(f"   - Created {len(products)} products")
        print(f"\nTest user credentials (all use password 'password123'):")
        for user in users:
            print(f"   - {user.email}")
        
    except Exception as e:
        print(f"\n❌ Error seeding database: {e}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == '__main__':
    seed_database()
