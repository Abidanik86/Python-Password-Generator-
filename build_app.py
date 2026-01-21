#!/usr/bin/env python3
"""
Build script to create executable for Password Generator
"""
import subprocess
import os

def build_exe():
    """Build the executable using PyInstaller"""
    
    # PyInstaller command with options
    cmd = [
        "pyinstaller",
        "--onefile",                    # Create single executable
        "--windowed",                   # No console window
        "--name=PasswordGenerator",     # Name of executable
        "--add-data=main.py;.",        # Include main script
        "--clean",                      # Clean PyInstaller cache
        "main.py"
    ]
    
    print("🚀 Building Password Generator executable...")
    print("This may take a few minutes...")
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Build successful!")
            print("📁 Executable created in 'dist' folder")
            print("🎯 You can now run PasswordGenerator.exe")
        else:
            print("❌ Build failed:")
            print(result.stderr)
            
    except Exception as e:
        print(f"❌ Error building: {e}")

if __name__ == "__main__":
    build_exe()