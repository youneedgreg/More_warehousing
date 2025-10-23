"""
ETL Transform Phase - Complete Python Script
Alternative to Jupyter notebook - run as standalone script
"""

import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')

class ETLTransform:
    """ETL Transform Phase Handler"""
    
    def __init__(self):
        self.df = None
        self.original_shape = None
        self.transformations = []
    
    def load_data(self):
        """Load combined dataset from extract phase"""
        print("="*80)
        print("LOADING DATA")
        print("="*80)
        
        self.df = pd.read_csv('data/combined_raw_data.csv')
        self.original_shape = self.df.shape
        
        print(f"\n✓ Data loaded: {self.df.shape[0]} rows × {self.df.shape[1]} columns")
    
    def transform_1_remove_duplicates(self):
        """Transformation 1: Remove Duplicates (Cleaning)"""
        print("\n" + "="*80)
        print("TRANSFORMATION 1: REMOVE DUPLICATES [CLEANING]")
        print("="*80)
        
        before = len(self.df)
        dup_count = self.df.duplicated().sum()
        
        print(f"\nBefore: {before} rows, {dup_count} duplicates")
        
        self.df = self.df.drop_duplicates(keep='first')
        
        after = len(self.df)
        print(f"After: {after} rows, {self.df.duplicated().sum()} duplicates")
        print(f"Removed: {before - after} records")
        
        self.transformations.append(
            f"Remove Duplicates: {before - after} records removed"
        )
    
    def transform_2_handle_missing(self):
        """Transformation 2: Handle Missing Values (Cleaning)"""
        print("\n" + "="*80)
        print("TRANSFORMATION 2: HANDLE MISSING VALUES [CLEANING]")
        print("="*80)
        
        before = self.df.isnull().sum().sum()
        
        print(f"\nBefore: {before} missing values")
        print(f"  quantity: {self.df['quantity'].isnull().sum()}")
        print(f"  unit_price: {self.df['unit_price'].isnull().sum()}")
        
        # Fill quantity with median
        quantity_median = self.df['quantity'].median()
        self.df['quantity'].fillna(quantity_median, inplace=True)
        
        # Fill unit_price with product mean
        self.df['unit_price'] = self.df.groupby('product')['unit_price'].transform(
            lambda x: x.fillna(x.mean())
        )
        
        after = self.df.isnull().sum().sum()
        print(f"\nAfter: {after} missing values")
        print(f"Filled: {before - after} values")
        
        self.transformations.append(
            f"Handle Missing: {before - after} values imputed"
        )
    
    def transform_3_fix_invalid(self):
        """Transformation 3: Fix Invalid Values (Cleaning)"""
        print("\n" + "="*80)
        print("TRANSFORMATION 3: FIX INVALID VALUES [CLEANING]")
        print("="*80)
        
        before = (self.df['quantity'] < 0).sum()
        
        print(f"\nBefore: {before} negative quantities")
        
        self.df['quantity'] = self.df['quantity'].abs()
        
        after = (self.df['quantity'] < 0).sum()
        print(f"After: {after} negative quantities")
        print(f"Fixed: {before} records")
        
        self.transformations.append(
            f"Fix Invalid: {before} negative values corrected"
        )
    
    def transform_4_standardize_text(self):
        """Transformation 4: Standardize Text (Standardization)"""
        print("\n" + "="*80)
        print("TRANSFORMATION 4: STANDARDIZE TEXT [STANDARDIZATION]")
        print("="*80)
        
        before = self.df['region'].nunique()
        
        print(f"\nBefore: {before} unique regions (with case issues)")
        
        self.df['region'] = self.df['region'].str.strip().str.title()
        self.df['category'] = self.df['category'].str.strip().str.title()
        self.df['payment_method'] = self.df['payment_method'].str.strip().str.title()
        
        after = self.df['region'].nunique()
        print(f"After: {after} unique regions (standardized)")
        print(f"Standardized: region, category, payment_method")
        
        self.transformations.append(
            "Standardize Text: 3 fields to title case"
        )
    
    def transform_5_convert_types(self):
        """Transformation 5: Convert Data Types (Structural)"""
        print("\n" + "="*80)
        print("TRANSFORMATION 5: CONVERT DATA TYPES [STRUCTURAL]")
        print("="*80)
        
        print(f"\nBefore: order_date type = {self.df['order_date'].dtype}")
        
        self.df['order_date'] = pd.to_datetime(self.df['order_date'])
        self.df['order_year'] = self.df['order_date'].dt.year
        self.df['order_month'] = self.df['order_date'].dt.month
        self.df['order_month_name'] = self.df['order_date'].dt.month_name()
        self.df['order_quarter'] = self.df['order_date'].dt.quarter
        self.df['order_day_of_week'] = self.df['order_date'].dt.day_name()
        
        print(f"After: order_date type = {self.df['order_date'].dtype}")
        print(f"Added: 5 date component columns")
        
        self.transformations.append(
            "Convert Types: dates + 5 components"
        )
    
    def transform_6_add_derived(self):
        """Transformation 6: Add Derived Columns (Enrichment)"""
        print("\n" + "="*80)
        print("TRANSFORMATION 6: ADD DERIVED COLUMNS [ENRICHMENT]")
        print("="*80)
        
        before = len(self.df.columns)
        
        print(f"\nBefore: {before} columns")
        
        self.df['total_amount'] = self.df['quantity'] * self.df['unit_price']
        self.df['total_cost'] = self.df['total_amount'] + self.df['shipping_cost']
        self.df['is_high_value'] = self.df['total_cost'] > 500
        self.df['profit'] = self.df['total_amount'] * 0.30
        
        after = len(self.df.columns)
        print(f"After: {after} columns")
        print(f"Added: {after - before} business metric columns")
        
        print(f"\nMetrics:")
        print(f"  Revenue: ${self.df['total_amount'].sum():,.2f}")
        print(f"  Profit: ${self.df['profit'].sum():,.2f}")
        
        self.transformations.append(
            f"Add Derived: 4 business metrics"
        )
    
    def transform_7_create_categories(self):
        """Transformation 7: Create Categorizations (Categorization)"""
        print("\n" + "="*80)
        print("TRANSFORMATION 7: CREATE CATEGORIZATIONS [CATEGORIZATION]")
        print("="*80)
        
        print(f"\nBefore: No categorical segments")
        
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
        
        self.df['spending_tier'] = self.df['total_cost'].apply(categorize_spending)
        
        # Price category
        self.df['price_category'] = pd.cut(
            self.df['unit_price'],
            bins=[0, 50, 200, 500, 2000],
            labels=['Low', 'Medium', 'High', 'Very High']
        )
        
        # Order size
        self.df['order_size'] = pd.cut(
            self.df['quantity'],
            bins=[0, 2, 5, 8, 100],
            labels=['Small', 'Medium', 'Large', 'Bulk']
        )
        
        print(f"After: 3 categorical segments created")
        print(f"\nSpending Tier:")
        print(self.df['spending_tier'].value_counts().to_dict())
        
        self.transformations.append(
            "Create Categories: 3 segmentation columns"
        )
    
    def save_data(self):
        """Save transformed datasets"""
        print("\n" + "="*80)
        print("SAVING TRANSFORMED DATA")
        print("="*80)
        
        # Save full dataset
        self.df.to_csv('transformed/transformed_full.csv', index=False)
        print(f"\n✓ Full dataset: transformed/transformed_full.csv")
        print(f"  Size: {len(self.df)} rows × {len(self.df.columns)} columns")
        
        # Save incremental
        df_sorted = self.df.sort_values('order_date', ascending=False)
        df_inc = df_sorted.head(1000)
        df_inc.to_csv('transformed/transformed_incremental.csv', index=False)
        print(f"\n✓ Incremental: transformed/transformed_incremental.csv")
        print(f"  Size: {len(df_inc)} rows × {len(df_inc.columns)} columns")
    
    def print_summary(self):
        """Print transformation summary"""
        print("\n" + "="*80)
        print("TRANSFORM PHASE SUMMARY")
        print("="*80)
        
        print("\n✅ Transformations Applied:")
        for i, trans in enumerate(self.transformations, 1):
            print(f"  [{i}] {trans}")
        
        print("\n📊 Data Quality:")
        print(f"  • Original: {self.original_shape[0]} rows × {self.original_shape[1]} cols")
        print(f"  • Final: {len(self.df)} rows × {len(self.df.columns)} cols")
        print(f"  • Missing values: {self.df.isnull().sum().sum()}")
        print(f"  • Duplicates: {self.df.duplicated().sum()}")
        
        print("\n💰 Business Value:")
        print(f"  • Revenue: ${self.df['total_amount'].sum():,.2f}")
        print(f"  • Profit: ${self.df['profit'].sum():,.2f}")
        print(f"  • High-value orders: {self.df['is_high_value'].sum()}")
        
        print("\n✅ Transform phase complete!")
    
    def run(self):
        """Execute complete transform phase"""
        try:
            self.load_data()
            self.transform_1_remove_duplicates()
            self.transform_2_handle_missing()
            self.transform_3_fix_invalid()
            self.transform_4_standardize_text()
            self.transform_5_convert_types()
            self.transform_6_add_derived()
            self.transform_7_create_categories()
            self.save_data()
            self.print_summary()
            return True
        except Exception as e:
            print(f"\n❌ Error in transform phase: {e}")
            import traceback
            traceback.print_exc()
            return False

def main():
    """Main execution"""
    print("\n" + "="*80)
    print("ETL TRANSFORM PHASE - STANDALONE SCRIPT")
    print("="*80 + "\n")
    
    transformer = ETLTransform()
    success = transformer.run()
    
    if success:
        print("\n" + "="*80)
        print("TRANSFORM PHASE COMPLETED SUCCESSFULLY! ✅")
        print("="*80 + "\n")
    else:
        print("\n❌ Transform phase failed!")
        exit(1)

if __name__ == "__main__":
    main()