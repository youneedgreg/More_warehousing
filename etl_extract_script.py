"""
ETL Extract Phase - Complete Python Script
Alternative to Jupyter notebook - run as standalone script
"""

import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')

class ETLExtract:
    """ETL Extract Phase Handler"""
    
    def __init__(self):
        self.df_main = None
        self.df_incremental = None
        self.df_combined = None
        self.quality_issues = []
    
    def load_datasets(self):
        """Load raw and incremental datasets"""
        print("="*80)
        print("STEP 1: LOADING DATASETS")
        print("="*80)
        
        self.df_main = pd.read_csv('data/raw_data.csv')
        print(f"\n✓ Main dataset loaded: {self.df_main.shape}")
        
        self.df_incremental = pd.read_csv('data/incremental_data.csv')
        print(f"✓ Incremental dataset loaded: {self.df_incremental.shape}")
    
    def profile_data(self):
        """Profile and display data characteristics"""
        print("\n" + "="*80)
        print("STEP 2: DATA PROFILING")
        print("="*80)
        
        print("\n📊 First 5 records:")
        print(self.df_main.head())
        
        print("\n📊 Data Info:")
        self.df_main.info()
        
        print("\n📊 Statistical Summary:")
        print(self.df_main.describe())
        
        print("\n📊 Categorical Summary:")
        print(self.df_main.describe(include=['object']))
    
    def assess_quality(self):
        """Identify data quality issues"""
        print("\n" + "="*80)
        print("STEP 3: DATA QUALITY ASSESSMENT")
        print("="*80)
        
        # Issue 1: Missing Values
        print("\n[Issue 1] MISSING VALUES:")
        missing = self.df_main.isnull().sum()
        missing_df = pd.DataFrame({
            'Column': missing.index,
            'Missing': missing.values,
            'Percentage': (missing.values / len(self.df_main) * 100).round(2)
        })
        missing_df = missing_df[missing_df['Missing'] > 0]
        print(missing_df.to_string(index=False))
        self.quality_issues.append(f"Missing values: {missing.sum()} total")
        
        # Issue 2: Duplicates
        print("\n[Issue 2] DUPLICATE RECORDS:")
        duplicates = self.df_main.duplicated().sum()
        print(f"  Duplicate rows: {duplicates} ({(duplicates/len(self.df_main)*100):.2f}%)")
        self.quality_issues.append(f"Duplicates: {duplicates} records")
        
        # Issue 3: Data Types
        print("\n[Issue 3] DATA TYPE ISSUES:")
        print(f"  order_date type: {self.df_main['order_date'].dtype}")
        if self.df_main['order_date'].dtype == 'object':
            print("  ⚠️ Dates stored as strings!")
            self.quality_issues.append("Data type: dates as strings")
        
        # Issue 4: Text Inconsistencies
        print("\n[Issue 4] TEXT CASE INCONSISTENCIES:")
        unique_sensitive = self.df_main['region'].nunique()
        unique_insensitive = self.df_main['region'].str.upper().nunique()
        print(f"  Unique regions (case-sensitive): {unique_sensitive}")
        print(f"  Unique regions (case-insensitive): {unique_insensitive}")
        if unique_sensitive > unique_insensitive:
            print("  ⚠️ Case inconsistencies found!")
            self.quality_issues.append("Text inconsistency: mixed case")
        
        # Issue 5: Invalid Values
        print("\n[Issue 5] INVALID VALUES:")
        negative_qty = (self.df_main['quantity'] < 0).sum()
        print(f"  Negative quantities: {negative_qty}")
        if negative_qty > 0:
            print("  ⚠️ Invalid negative values found!")
            self.quality_issues.append(f"Invalid values: {negative_qty} negative quantities")
    
    def merge_datasets(self):
        """Merge main and incremental datasets"""
        print("\n" + "="*80)
        print("STEP 4: MERGING DATASETS")
        print("="*80)
        
        print("\nRationale for Merging:")
        print("  • Incremental data contains recent transactions")
        print("  • Need complete historical view for analysis")
        print("  • Simulates real-world periodic data loading")
        
        print(f"\nBefore merge:")
        print(f"  Main: {len(self.df_main)} rows")
        print(f"  Incremental: {len(self.df_incremental)} rows")
        
        self.df_combined = pd.concat([self.df_main, self.df_incremental], 
                                     ignore_index=True)
        
        print(f"\nAfter merge:")
        print(f"  Combined: {len(self.df_combined)} rows")
        print(f"  ✓ Verification: {len(self.df_combined) == len(self.df_main) + len(self.df_incremental)}")
    
    def save_data(self):
        """Save combined dataset"""
        print("\n" + "="*80)
        print("STEP 5: SAVING VALIDATED DATA")
        print("="*80)
        
        self.df_combined.to_csv('data/combined_raw_data.csv', index=False)
        
        print("\n✓ Data saved successfully!")
        print(f"  File: data/combined_raw_data.csv")
        print(f"  Size: {len(self.df_combined)} rows × {len(self.df_combined.columns)} columns")
    
    def print_summary(self):
        """Print extract phase summary"""
        print("\n" + "="*80)
        print("EXTRACT PHASE SUMMARY")
        print("="*80)
        
        print("\n✅ Tasks Completed:")
        print("  [✓] Loaded datasets")
        print("  [✓] Profiled data (.head, .info, .describe)")
        print("  [✓] Identified 5 quality issues:")
        for i, issue in enumerate(self.quality_issues, 1):
            print(f"      {i}. {issue}")
        print("  [✓] Merged datasets")
        print("  [✓] Saved combined data")
        
        print("\n📊 Final Statistics:")
        print(f"  • Total records: {len(self.df_combined)}")
        print(f"  • Total columns: {len(self.df_combined.columns)}")
        print(f"  • Missing values: {self.df_combined.isnull().sum().sum()}")
        print(f"  • Duplicates: {self.df_combined.duplicated().sum()}")
        
        print("\n✅ Extract phase complete! Ready for transformation.")
    
    def run(self):
        """Execute complete extract phase"""
        try:
            self.load_datasets()
            self.profile_data()
            self.assess_quality()
            self.merge_datasets()
            self.save_data()
            self.print_summary()
            return True
        except Exception as e:
            print(f"\n❌ Error in extract phase: {e}")
            return False

def main():
    """Main execution"""
    print("\n" + "="*80)
    print("ETL EXTRACT PHASE - STANDALONE SCRIPT")
    print("="*80 + "\n")
    
    extractor = ETLExtract()
    success = extractor.run()
    
    if success:
        print("\n" + "="*80)
        print("EXTRACT PHASE COMPLETED SUCCESSFULLY! ✅")
        print("="*80 + "\n")
    else:
        print("\n❌ Extract phase failed!")
        exit(1)

if __name__ == "__main__":
    main()