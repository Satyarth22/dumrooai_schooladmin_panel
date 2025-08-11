#!/usr/bin/env python3
"""
Simple test script for the School Admin Panel
"""

import pandas as pd
import os

def test_basic_setup():
    """Test basic setup and data loading"""
    print("🎓 School Admin Panel - Basic Test")
    print("=" * 40)
    
    # Test 1: Check if students.csv exists
    print("1. Checking if students.csv exists...")
    if os.path.exists("students.csv"):
        print("   ✅ students.csv found")
    else:
        print("   ❌ students.csv not found")
        return False
    
    # Test 2: Try to load the data
    print("2. Loading student data...")
    try:
        data = pd.read_csv("students.csv")
        print(f"   ✅ Loaded {len(data)} student records")
        print(f"   ✅ Columns: {list(data.columns)}")
    except Exception as e:
        print(f"   ❌ Error loading data: {e}")
        return False
    
    # Test 3: Check data structure
    print("3. Checking data structure...")
    expected_columns = ['student_name', 'class', 'submission_status', 'quiz_score', 'quiz_date', 'region']
    actual_columns = list(data.columns)
    
    if set(expected_columns) == set(actual_columns):
        print("   ✅ All expected columns present")
    else:
        print(f"   ❌ Missing columns. Expected: {expected_columns}")
        print(f"   ❌ Found: {actual_columns}")
        return False
    
    # Test 4: Check for sample data
    print("4. Checking sample data...")
    if len(data) >= 15:
        print(f"   ✅ Found {len(data)} records (minimum 15 required)")
    else:
        print(f"   ❌ Only {len(data)} records found (need at least 15)")
        return False
    
    # Test 5: Check unique values
    print("5. Checking data variety...")
    classes = data['class'].unique()
    regions = data['region'].unique()
    print(f"   ✅ Classes: {list(classes)}")
    print(f"   ✅ Regions: {list(regions)}")
    
    print("\n🎉 All basic tests passed!")
    print("\n📋 Next steps:")
    print("   1. Install dependencies: pip install -r requirements.txt")
    print("   2. Run the app: streamlit run app.py")
    print("   3. Open browser to: http://localhost:8501")
    
    return True

if __name__ == "__main__":
    test_basic_setup()
