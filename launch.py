#!/usr/bin/env python3
"""
Launcher script for drvr. application
Installs dependencies and runs the app
"""
import subprocess
import sys
import os

def main():
    print("=" * 50)
    print("  drvr. - Setup and Run")
    print("=" * 50)
    print()
    print("Installing required dependencies...")
    print()
    
    # Install requirements
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
    except subprocess.CalledProcessError:
        print()
        print("ERROR: Failed to install dependencies.")
        print("Please check your internet connection and try again.")
        input("Press Enter to exit...")
        sys.exit(1)
    
    print()
    print("=" * 50)
    print("  Dependencies installed successfully!")
    print("=" * 50)
    print()
    print("Starting the application...")
    print()
    
    # Run the main app
    try:
        subprocess.run([sys.executable, "uche_project.py"], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Application exited with error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
