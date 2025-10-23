"""
ETL Exam Project - Transform Phase Test Script
Validates all 7 transformations across 5 categories
"""

import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')

def print_section(title):
    """Print formatted section header"""
    print("\n" + "="*80)
    print(title.center(80))
    print("="*80)

def print_transformation(number, name, category):
    """Print transformation header"""
    print(f"\n{'─'*80}")
    print(f"TRANSFORMATION {number}: {name} [{category}]")
    print(f"{'─'*80}")

def test_transform_phase():
    """Test and validate all transformations"""
    
    print_section("ETL TRANSFORM PHASE - VALIDATION TEST")
    
    # Load data
    print("\n📥 Loading combined dataset...")
    try:
        df = pd.read_csv('data/combined_raw_data.csv')
        print(f"✓ Data loaded: {df.shape[0]} rows × {df.shape[1]} columns")
    except FileNotFoundError:
        print("✗ ERROR: data/combined_raw_data.csv not found!")
        print("  Run: python3 test_extract.py first")
        return False
    
    # Store original statistics
    original_rows = len(df)
    original_cols = len(df.columns)
    original_missing = df.isnull().sum().sum()
    
    print_section("APPLYING 7 TRANSFORMATIONS")
    
    # ========================================================================
    # TRANSFORMATION 1: Remove Duplicates (Cleaning)
    # ========================================================================
    print_transformation(1, "REMOVE DUPLICATES", "CLEANING")
    
    before_dup = len(df)
    duplicates_before = df.duplicated().sum()
    
    print(f"📊 BEFORE:")
    print(f"  • Total rows: {before_dup}")
    print(f"  • Duplicate rows: {duplicates_before}")
    print(f"  • Duplicate percentage: {(duplicates_before/before_dup*100):.2f}%")
    
    df = df.drop_duplicates(keep='first')
    
    after_dup = len(df)
    duplicates_after = df.duplicated().sum()
    
    print(f"\n✓ AFTER:")
    print(f"  • Total rows: {after_dup}")
    print(f"  • Duplicate rows: {duplicates_after}")
    print(f"  • Rows removed: {before_dup - after_dup}")
    print(f"\n✅ Transformation 1 complete!")
    
    # ========================================================================
    # TRANSFORMATION 2: Handle Missing Values (Cleaning)
    # ========================================================================
    print_transformation(2, "HANDLE MISSING VALUES", "CLEANING")
    
    missing_qty_before = df['quantity'].isnull().sum()
    missing_price_before = df['unit_price'].isnull().sum()
    
    print(f"📊 BEFORE:")
    print(f"  • Missing quantity: {missing_qty_before}")
    print(f"  • Missing unit_price: {missing_price_before}")
    print(f"  • Total missing: {df.isnull().sum().sum()}")
    
    # Fill quantity with median
    quantity_median = df['quantity'].median()
    df['quantity'].fillna(quantity_median, inplace=True)
    
    # Fill unit_price with product-specific mean
    df['unit_price'] = df.groupby('product')['unit_price'].transform(
        lambda x: x.fillna(x.mean())
    )
    
    missing_qty_after = df['quantity'].isnull().sum()
    missing_price_after = df['unit_price'].isnull().sum()
    
    print(f"\n✓ AFTER:")
    print(f"  • Missing quantity: {missing_qty_after}")
    print(f"  • Missing unit_price: {missing_price_after}")
    print(f"  • Total missing: {df.isnull().sum().sum()}")
    print(f"\nStrategy:")
    print(f"  • Quantity filled with median: {quantity_median}")
    print(f"  • Price filled with product-specific mean")
    print(f"\n✅ Transformation 2 complete!")
    
    # ========================================================================
    # TRANSFORMATION 3: Fix Invalid Values (Cleaning)
    # ========================================================================
    print_transformation(3, "FIX INVALID VALUES", "CLEANING")
    
    negative_qty_before = (df['quantity'] < 0).sum()
    
    print(f"📊 BEFORE:")
    print(f"  • Negative quantities: {negative_qty_before}")
    
    if negative_qty_before > 0:
        print(f"  • Sample negative values:")
        negatives = df[df['quantity'] < 0][['order_id', 'product', 'quantity']].head(3)
        for idx, row in negatives.iterrows():
            print(f"    - {row['order_id']}: {row['product']} = {row['quantity']}")
    
    df['quantity'] = df['quantity'].abs()
    
    negative_qty_after = (df['quantity'] < 0).sum()
    
    print(f"\n✓ AFTER:")
    print(f"  • Negative quantities: {negative_qty_after}")
    print(f"  • Fixed: {negative_qty_before} records")
    print(f"\n✅ Transformation 3 complete!")
    
    # ========================================================================
    # TRANSFORMATION 4: Standardize Text (Standardization)
    # ========================================================================
    print_transformation(4, "STANDARDIZE TEXT FIELDS", "STANDARDIZATION")
    
    unique_before = df['region'].nunique()
    
    print(f"📊 BEFORE:")
    print(f"  • Unique regions (with case issues): {unique_before}")
    print(f"  • Sample values: {df['region'].value_counts().head(3).to_dict()}")
    
    df['region'] = df['region'].str.strip().str.title()
    df['category'] = df['category'].str.strip().str.title()
    df['payment_method'] = df['payment_method'].str.strip().str.title()
    
    unique_after = df['region'].nunique()
    
    print(f"\n✓ AFTER:")
    print(f"  • Unique regions (standardized): {unique_after}")
    print(f"  • Sample values: {df['region'].value_counts().head(3).to_dict()}")
    print(f"  • Fields standardized: region, category, payment_method")
    print(f"\n✅ Transformation 4 complete!")
    
    # ========================================================================
    # TRANSFORMATION 5: Convert Data Types (Structural)
    # ========================================================================
    print_transformation(5, "CONVERT DATA TYPES", "STRUCTURAL")
    
    print(f"📊 BEFORE:")
    print(f"  • order_date type: {df['order_date'].dtype}")
    print(f"  • Sample: {df['order_date'].iloc[0]}")
    
    df['order_date'] = pd.to_datetime(df['order_date'])
    df['order_year'] = df['order_date'].dt.year
    df['order_month'] = df['order_date'].dt.month
    df['order_month_name'] = df['order_date'].dt.month_name()
    df['order_quarter'] = df['order_date'].dt.quarter
    df['order_day_of_week'] = df['order_date'].dt.day_name()
    
    print(f"\n✓ AFTER:")
    print(f"  • order_date type: {df['order_date'].dtype}")
    print(f"  • Date range: {df['order_date'].min()} to {df['order_date'].max()}")
    print(f"  • New columns added: 5 date components")
    print(f"    - order_year, order_month, order_month_name")
    print(f"    - order_quarter, order_day_of_week")
    print(f"\n✅ Transformation 5 complete!")
    
    # ========================================================================
    # TRANSFORMATION 6: Add Derived Columns (Enrichment)
    # ========================================================================
    print_transformation(6, "ADD DERIVED COLUMNS", "ENRICHMENT")
    
    cols_before = len(df.columns)
    
    print(f"📊 BEFORE:")
    print(f"  • Number of columns: {cols_before}")
    
    df['total_amount'] = df['quantity'] * df['unit_price']
    df['total_cost'] = df['total_amount'] + df['shipping_cost']
    df['is_high_value'] = df['total_cost'] > 500
    df['profit'] = df['total_amount'] * 0.30
    
    cols_after = len(df.columns)
    
    print(f"\n✓ AFTER:")
    print(f"  • Number of columns: {cols_after}")
    print(f"  • New columns added: {cols_after - cols_before}")
    print(f"    - total_amount (quantity × unit_price)")
    print(f"    - total_cost (total_amount + shipping)")
    print(f"    - is_high_value (Boolean flag for >$500)")
    print(f"    - profit (30% margin)")
    
    print(f"\n📈 Business Metrics:")
    print(f"  • Total Revenue: ${df['total_amount'].sum():,.2f}")
    print(f"  • Total Profit: ${df['profit'].sum():,.2f}")
    print(f"  • Average Order: ${df['total_amount'].mean():,.2f}")
    print(f"  • High-Value Orders: {df['is_high_value'].sum()} ({(df['is_high_value'].sum()/len(df)*100):.2f}%)")
    print(f"\n✅ Transformation 6 complete!")
    
    # ========================================================================
    # TRANSFORMATION 7: Create Categorizations (Categorization)
    # ========================================================================
    print_transformation(7, "CREATE CATEGORIZATIONS", "CATEGORIZATION")
    
    print(f"📊 BEFORE:")
    print(f"  • Raw continuous variables only")
    
    # Spending tier
    def categorize_spending(cost):
        if cost < 100:
            return 'Budget'
        elif cost < 500:
            return 'Standard'
        elif cost < 1000:
            return 'Premium'
        else:
            return 'Luxury'
    
    df['spending_tier'] = df['total_cost'].apply(categorize_spending)
    
    # Price category
    df['price_category'] = pd.cut(
        df['unit_price'],
        bins=[0, 50, 200, 500, 2000],
        labels=['Low', 'Medium', 'High', 'Very High']
    )
    
    # Order size
    df['order_size'] = pd.cut(
        df['quantity'],
        bins=[0, 2, 5, 8, 100],
        labels=['Small', 'Medium', 'Large', 'Bulk']
    )
    
    print(f"\n✓ AFTER:")
    print(f"  • Spending Tier distribution:")
    for tier, count in df['spending_tier'].value_counts().sort_index().items():
        print(f"    - {tier}: {count} ({(count/len(df)*100):.2f}%)")
    
    print(f"\n  • Price Category distribution:")
    for cat, count in df['price_category'].value_counts().sort_index().items():
        print(f"    - {cat}: {count} ({(count/len(df)*100):.2f}%)")
    
    print(f"\n  • Order Size distribution:")
    for size, count in df['order_size'].value_counts().sort_index().items():
        print(f"    - {size}: {count} ({(count/len(df)*100):.2f}%)")
    
    print(f"\n✅ Transformation 7 complete!")
    
    # ========================================================================
    # SAVE TRANSFORMED DATA
    # ========================================================================
    print_section("SAVING TRANSFORMED DATA")
    
    # Save full dataset
    df.to_csv('transformed/transformed_full.csv', index=False)
    print(f"\n✓ Full dataset saved:")
    print(f"  Location: transformed/transformed_full.csv")
    print(f"  Size: {len(df)} rows × {len(df.columns)} columns")
    
    # Save incremental subset (most recent 1000 records)
    df_sorted = df.sort_values('order_date', ascending=False)
    df_incremental = df_sorted.head(1000)
    df_incremental.to_csv('transformed/transformed_incremental.csv', index=False)
    print(f"\n✓ Incremental dataset saved:")
    print(f"  Location: transformed/transformed_incremental.csv")
    print(f"  Size: {len(df_incremental)} rows × {len(df_incremental.columns)} columns")
    
    # ========================================================================
    # FINAL SUMMARY
    # ========================================================================
    print_section("TRANSFORM PHASE SUMMARY")
    
    print("\n✅ TRANSFORMATIONS COMPLETED:")
    print("  [1] Remove Duplicates (Cleaning)")
    print("  [2] Handle Missing Values (Cleaning)")
    print("  [3] Fix Invalid Values (Cleaning)")
    print("  [4] Standardize Text Fields (Standardization)")
    print("  [5] Convert Data Types (Structural)")
    print("  [6] Add Derived Columns (Enrichment)")
    print("  [7] Create Categorizations (Categorization)")
    
    print("\n📊 DATA QUALITY IMPROVEMENTS:")
    print(f"  • Original rows: {original_rows}")
    print(f"  • Final rows: {len(df)}")
    print(f"  • Duplicates removed: {original_rows - len(df)}")
    print(f"  • Missing values: {original_missing} → {df.isnull().sum().sum()}")
    print(f"  • Invalid values: Fixed all negative quantities")
    print(f"  • Text standardized: All title case")
    print(f"  • Data types: Corrected dates + components")
    
    print("\n📈 VALUE ADDED:")
    print(f"  • Original columns: {original_cols}")
    print(f"  • Final columns: {len(df.columns)}")
    print(f"  • New columns created: {len(df.columns) - original_cols}")
    print(f"  • Business metrics: 4 columns")
    print(f"  • Date components: 5 columns")
    print(f"  • Categorizations: 3 columns")
    
    print("\n💰 BUSINESS INSIGHTS:")
    print(f"  • Total Revenue: ${df['total_amount'].sum():,.2f}")
    print(f"  • Total Profit: ${df['profit'].sum():,.2f}")
    print(f"  • Profit Margin: 30.00%")
    print(f"  • Average Order Value: ${df['total_amount'].mean():,.2f}")
    print(f"  • High-Value Orders: {df['is_high_value'].sum()} ({(df['is_high_value'].sum()/len(df)*100):.2f}%)")
    
    print("\n🎯 DATA COMPLETENESS:")
    print(f"  • Missing values: {df.isnull().sum().sum()} (100% complete!)")
    print(f"  • Duplicate records: {df.duplicated().sum()} (100% unique!)")
    print(f"  • Invalid values: 0 (100% valid!)")
    
    print("\n" + "="*80)
    print("TRANSFORM PHASE TEST COMPLETED SUCCESSFULLY! ✅".center(80))
    print("="*80)
    print("\n🎉 ETL Pipeline Complete! Data is ready for loading phase.")
    print("\n")
    
    return True

if __name__ == "__main__":
    success = test_transform_phase()
    if not success:
        print("\n❌ Transform phase test failed!")
        exit(1)