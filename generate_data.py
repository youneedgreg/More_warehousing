"""
ETL Exam Project - Data Generation Script
Generates realistic synthetic retail sales data with intentional quality issues
"""

import pandas as pd
import numpy as np
from faker import Faker
from datetime import datetime
import random
import os

# Set seeds for reproducibility
np.random.seed(42)
random.seed(42)
fake = Faker()
Faker.seed(42)

def create_directories():
    """Create necessary directories if they don't exist"""
    directories = ['data', 'transformed']
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"✓ Created directory: {directory}/")

def generate_retail_data(n_rows, start_date, end_date):
    """Generate synthetic retail sales data with quality issues"""
    
    # Product catalog
    products = ['Laptop', 'Smartphone', 'Tablet', 'Headphones', 'Smartwatch',
                'Camera', 'Speaker', 'Monitor', 'Keyboard', 'Mouse',
                'Printer', 'Router', 'Hard Drive', 'USB Cable', 'Charger']
    
    categories = ['Electronics', 'Accessories', 'Computing', 'Audio', 'Storage']
    regions = ['North', 'South', 'East', 'West', 'Central']
    payment_methods = ['Credit Card', 'Debit Card', 'PayPal', 'Cash', 'Bank Transfer']
    
    # Generate base data
    data = {
        'order_id': [f'ORD{str(i).zfill(6)}' for i in range(1, n_rows + 1)],
        'customer_id': [f'CUST{random.randint(1000, 9999)}' for _ in range(n_rows)],
        'customer_name': [fake.name() for _ in range(n_rows)],
        'product': np.random.choice(products, n_rows),
        'category': np.random.choice(categories, n_rows),
        'quantity': np.random.randint(1, 10, n_rows),
        'unit_price': np.round(np.random.uniform(15.99, 1999.99, n_rows), 2),
        'order_date': [fake.date_between(start_date=start_date, end_date=end_date) 
                       for _ in range(n_rows)],
        'region': np.random.choice(regions, n_rows),
        'payment_method': np.random.choice(payment_methods, n_rows),
        'shipping_cost': np.round(np.random.uniform(5.00, 50.00, n_rows), 2),
        'customer_email': [fake.email() for _ in range(n_rows)]
    }
    
    df = pd.DataFrame(data)
    
    # Introduce intentional data quality issues
    
    # 1. Missing values in quantity (~5%)
    missing_qty_indices = np.random.choice(df.index, size=int(0.05 * n_rows), replace=False)
    df.loc[missing_qty_indices, 'quantity'] = np.nan
    
    # 2. Missing values in unit_price (~3%)
    missing_price_indices = np.random.choice(df.index, size=int(0.03 * n_rows), replace=False)
    df.loc[missing_price_indices, 'unit_price'] = np.nan
    
    # 3. Duplicate records (~2%)
    duplicate_indices = np.random.choice(df.index, size=int(0.02 * n_rows), replace=False)
    df = pd.concat([df, df.loc[duplicate_indices]], ignore_index=True)
    
    # 4. Inconsistent case in region (~10%)
    inconsistent_indices = np.random.choice(df.index, size=int(0.1 * len(df)), replace=False)
    df.loc[inconsistent_indices, 'region'] = df.loc[inconsistent_indices, 'region'].str.lower()
    
    # 5. Negative quantities (data entry errors)
    error_indices = np.random.choice(df[df['quantity'].notna()].index, size=10, replace=False)
    df.loc[error_indices, 'quantity'] = -abs(df.loc[error_indices, 'quantity'])
    
    # 6. Convert dates to string (type inconsistency)
    df['order_date'] = df['order_date'].astype(str)
    
    return df

def main():
    """Main execution function"""
    print("="*80)
    print("ETL EXAM PROJECT - DATA GENERATION")
    print("="*80)
    
    # Create directories first
    print("\n[0/2] Creating directories...")
    create_directories()
    
    # Generate main dataset (Jan 2023 - Aug 2024)
    print("\n[1/2] Generating main dataset...")
    main_df = generate_retail_data(9000, datetime(2023, 1, 1), datetime(2024, 8, 31))
    main_df.to_csv('data/raw_data.csv', index=False)
    print(f"✓ Main dataset created: {len(main_df)} rows")
    print(f"  Location: data/raw_data.csv")
    
    # Generate incremental dataset (Sept 2024 - Oct 2024)
    print("\n[2/2] Generating incremental dataset...")
    incremental_df = generate_retail_data(1000, datetime(2024, 9, 1), datetime(2024, 10, 15))
    
    # Adjust order IDs for incremental data
    start_id = 9001
    incremental_df['order_id'] = [f'ORD{str(i).zfill(6)}' 
                                   for i in range(start_id, start_id + len(incremental_df))]
    incremental_df.to_csv('data/incremental_data.csv', index=False)
    print(f"✓ Incremental dataset created: {len(incremental_df)} rows")
    print(f"  Location: data/incremental_data.csv")
    
    # Summary
    print("\n" + "="*80)
    print("DATA GENERATION COMPLETE!")
    print("="*80)
    print(f"\nTotal records generated: {len(main_df) + len(incremental_df)}")
    print(f"Main dataset: {len(main_df)} rows")
    print(f"Incremental dataset: {len(incremental_df)} rows")
    print("\nIntentional quality issues included:")
    print("  • Missing values (~5% in quantity, ~3% in unit_price)")
    print("  • Duplicate records (~2%)")
    print("  • Negative quantities (~10 records)")
    print("  • Inconsistent text case (~10%)")
    print("  • Incorrect data types (dates as strings)")
    print("\n✅ Ready for Extract phase!")
    print("\nNext step: Run 'python test_extract.py'")

if __name__ == "__main__":
    main()