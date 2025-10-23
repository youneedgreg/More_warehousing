"""
Master test script - runs complete ETL pipeline (Windows Compatible)
"""

import subprocess
import sys
import os
import platform

def get_python_command():
    """Get the correct Python command for the current OS"""
    if platform.system() == "Windows":
        return "python"
    else:
        return "python3"

def run_command(cmd, description):
    """Run a command and check if it succeeds"""
    print("\n" + "="*80)
    print(f"RUNNING: {description}")
    print("="*80)
    
    try:
        result = subprocess.run(cmd, shell=True, check=True, 
                              capture_output=False, text=True)
        print(f"\n✅ {description} - SUCCESS")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n❌ {description} - FAILED")
        print(f"Error: {e}")
        return False

def main():
    """Run complete ETL pipeline"""
    
    print("="*80)
    print("ETL EXAM PROJECT - COMPLETE PIPELINE TEST")
    print(f"Platform: {platform.system()}")
    print("="*80)
    
    # Check if we're in the right directory
    if not os.path.exists('data'):
        os.makedirs('data')
    if not os.path.exists('transformed'):
        os.makedirs('transformed')
    
    # Get correct Python command
    python_cmd = get_python_command()
    print(f"\nUsing Python command: {python_cmd}")
    
    tests = [
        (f"{python_cmd} generate_data.py", "Data Generation"),
        (f"{python_cmd} test_extract.py", "Extract Phase Test"),
        (f"{python_cmd} test_transform.py", "Transform Phase Test"),
    ]
    
    results = []
    for cmd, desc in tests:
        success = run_command(cmd, desc)
        results.append((desc, success))
    
    # Final summary
    print("\n" + "="*80)
    print("FINAL TEST SUMMARY")
    print("="*80)
    
    all_passed = True
    for desc, success in results:
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{status} - {desc}")
        if not success:
            all_passed = False
    
    print("\n" + "="*80)
    if all_passed:
        print("ALL TESTS PASSED! ✅".center(80))
        print("="*80)
        print("\n🎉 ETL Pipeline Complete!")
        print("\nGenerated files:")
        print("  • data/raw_data.csv")
        print("  • data/incremental_data.csv")
        print("  • data/combined_raw_data.csv")
        print("  • transformed/transformed_full.csv")
        print("  • transformed/transformed_incremental.csv")
        print("\n✅ Project is ready for submission!")
    else:
        print("SOME TESTS FAILED! ❌".center(80))
        print("="*80)
        sys.exit(1)

if __name__ == "__main__":
    main()
