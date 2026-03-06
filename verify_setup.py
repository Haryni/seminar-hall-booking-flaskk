#!/usr/bin/env python3
"""
Verification script to check if all dependencies are installed
and the application can start properly.
Run this before starting the application to ensure everything is configured.
"""

import sys
import subprocess

def check_python_version():
    """Check if Python version is 3.7 or higher"""
    print("✓ Checking Python version...")
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print(f"  ✗ Python 3.7+ required, but {version.major}.{version.minor} found")
        return False
    print(f"  ✓ Python {version.major}.{version.minor}.{version.micro}")
    return True

def check_dependencies():
    """Check if all required packages are installed"""
    print("\n✓ Checking dependencies...")
    
    required_packages = {
        'Flask': '2.3.3',
        'flask_sqlalchemy': '3.0.5',
        'werkzeug': '2.3.7',
    }
    
    try:
        import flask
        print(f"  ✓ Flask {flask.__version__}")
    except ImportError:
        print("  ✗ Flask not installed. Run: pip install -r requirements.txt")
        return False
    
    try:
        import flask_sqlalchemy
        print(f"  ✓ Flask-SQLAlchemy installed")
    except ImportError:
        print("  ✗ Flask-SQLAlchemy not installed. Run: pip install -r requirements.txt")
        return False
    
    try:
        import werkzeug
        print(f"  ✓ Werkzeug {werkzeug.__version__}")
    except ImportError:
        print("  ✗ Werkzeug not installed. Run: pip install -r requirements.txt")
        return False
    
    return True

def check_folders():
    """Check if required folders exist"""
    print("\n✓ Checking folder structure...")
    
    import os
    
    folders = ['templates', 'static', 'uploads']
    for folder in folders:
        if os.path.isdir(folder):
            print(f"  ✓ {folder}/ exists")
        else:
            print(f"  ✗ {folder}/ missing!")
            return False
    
    return True

def check_files():
    """Check if required files exist"""
    print("\n✓ Checking required files...")
    
    import os
    
    files = [
        'app.py',
        'config.py',
        'database.py',
        'requirements.txt',
        'README.md',
        'QUICKSTART.md',
        'templates/base.html',
        'templates/index.html',
        'templates/login.html',
        'static/style.css',
    ]
    
    for file in files:
        if os.path.isfile(file):
            print(f"  ✓ {file}")
        else:
            print(f"  ✗ {file} missing!")
            return False
    
    return True

def test_app_import():
    """Test if the Flask app can be imported"""
    print("\n✓ Testing Flask app import...")
    
    try:
        from app import app
        print("  ✓ Flask app imports successfully")
        return True
    except Exception as e:
        print(f"  ✗ Error importing app: {e}")
        return False

def main():
    """Run all checks"""
    print("=" * 50)
    print("SEMINAR HALL BOOKING SYSTEM - SETUP VERIFICATION")
    print("=" * 50)
    print()
    
    checks = [
        check_python_version,
        check_dependencies,
        check_folders,
        check_files,
        test_app_import,
    ]
    
    results = []
    for check in checks:
        try:
            result = check()
            results.append(result)
        except Exception as e:
            print(f"  ✗ Check failed with error: {e}")
            results.append(False)
    
    print("\n" + "=" * 50)
    if all(results):
        print("✓ ALL CHECKS PASSED!")
        print("\nYou can now run: python app.py")
        print("Then open http://localhost:5000 in your browser")
        return 0
    else:
        print("✗ SOME CHECKS FAILED!")
        print("\nPlease fix the issues above before running the application.")
        return 1

if __name__ == '__main__':
    sys.exit(main())
