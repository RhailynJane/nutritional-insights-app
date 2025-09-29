import sys
import os

def test_imports():
    """Test that all required imports work"""
    try:
        from azure.storage.blob import BlobServiceClient
        import pandas as pd
        import json
        import io
        print("✅ All imports successful")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_file_structure():
    """Test that required files exist"""
    required_files = ['lambda_function.py', 'requirements.txt', 'Dockerfile']
    missing_files = []
    
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print(f"❌ Missing files: {missing_files}")
        return False
    else:
        print("✅ All required files present")
        return True

def test_function_logic():
    """Test basic function logic without external dependencies"""
    try:
        # Test that we can read and parse the function
        with open('lambda_function.py', 'r') as f:
            content = f.read()
        
        # Check for required components
        checks = [
            'BlobServiceClient' in content,
            'pandas' in content,
            'process_nutritional_data_from_azurite' in content
        ]
        
        if all(checks):
            print("✅ Function structure looks good")
            return True
        else:
            print("❌ Function missing required components")
            return False
            
    except Exception as e:
        print(f"❌ Error testing function: {e}")
        return False

if __name__ == "__main__":
    print("Running CI/CD tests...")
    print("=" * 50)
    
    tests = [
        test_imports(),
        test_file_structure(),
        test_function_logic()
    ]
    
    print("=" * 50)
    if all(tests):
        print("🎉 All tests passed!")
        sys.exit(0)
    else:
        print("💥 Some tests failed!")
        sys.exit(1)
