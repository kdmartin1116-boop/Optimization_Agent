"""
Demonstration script for the PC Optimization Agent

This script creates various test files and then demonstrates 
different usage modes of the optimizer.
"""

import os
import shutil
import subprocess
import time

def create_test_environment():
    """Create a test directory structure with various file types and duplicates"""
    
    # Clean up any existing test environment
    if os.path.exists("test_env"):
        shutil.rmtree("test_env")
    
    # Create test directory structure
    os.makedirs("test_env/documents", exist_ok=True)
    os.makedirs("test_env/images", exist_ok=True)
    os.makedirs("test_env/temp", exist_ok=True)
    os.makedirs("test_env/mixed", exist_ok=True)
    
    print("📁 Creating test environment...")
    
    # Create various file types
    files_to_create = {
        "test_env/documents/report.txt": "This is an important report document.",
        "test_env/documents/presentation.ppt": "PowerPoint presentation content",
        "test_env/documents/spreadsheet.xlsx": "Excel spreadsheet data",
        "test_env/images/photo1.jpg": "JPEG image data",
        "test_env/images/graphic.png": "PNG image content",
        "test_env/temp/cache.tmp": "Temporary cache file",
        "test_env/temp/session.log": "Application log file content",
        "test_env/temp/backup.bak": "Backup file content",
        "test_env/mixed/script.py": "print('Hello World')",
        "test_env/mixed/webpage.html": "<html><body>Hello</body></html>",
    }
    
    # Create duplicates
    duplicates = {
        "test_env/documents/report_copy.txt": "This is an important report document.",  # Duplicate of report.txt
        "test_env/mixed/report_duplicate.txt": "This is an important report document.",  # Another duplicate
        "test_env/images/photo1_backup.jpg": "JPEG image data",  # Duplicate of photo1.jpg
    }
    
    # Write all files
    all_files = {**files_to_create, **duplicates}
    for file_path, content in all_files.items():
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
    
    # Create a large file
    large_content = "Large file content. " * 10000  # ~200KB
    with open("test_env/mixed/large_file.dat", 'w', encoding='utf-8') as f:
        f.write(large_content)
    
    print(f"✅ Created {len(all_files) + 1} test files with duplicates and various categories")

def run_demo_commands():
    """Run various optimizer commands to demonstrate capabilities"""
    
    print("\n" + "="*60)
    print("🚀 PC OPTIMIZATION AGENT DEMONSTRATION")
    print("="*60)
    
    demos = [
        {
            "title": "📊 Basic Scan - Show file categories and duplicates",
            "command": ["python", "optimizer.py", "test_env", "--dry-run"]
        },
        {
            "title": "🔍 Large File Detection - Files over 100KB", 
            "command": ["python", "optimizer.py", "test_env", "--large-files", "0.1", "--dry-run"]
        },
        {
            "title": "🤖 Auto-cleanup (First Strategy) - Keep first occurrence of duplicates",
            "command": ["python", "optimizer.py", "test_env", "--auto-delete", "--dry-run", "--keep-strategy", "first"]
        },
        {
            "title": "🕒 Auto-cleanup (Newest Strategy) - Keep newest files",
            "command": ["python", "optimizer.py", "test_env", "--auto-delete", "--dry-run", "--keep-strategy", "newest"] 
        },
        {
            "title": "💾 Backup Mode - Would create backups before deletion",
            "command": ["python", "optimizer.py", "test_env", "--auto-delete", "--backup", "--dry-run"]
        }
    ]
    
    for i, demo in enumerate(demos, 1):
        print(f"\n📝 Demo {i}: {demo['title']}")
        print("-" * 50)
        
        try:
            result = subprocess.run(demo['command'], capture_output=True, text=True, timeout=30)
            if result.returncode == 0:
                print(result.stdout)
            else:
                print(f"❌ Error: {result.stderr}")
        except subprocess.TimeoutExpired:
            print("⏱️ Command timed out")
        except Exception as e:
            print(f"❌ Error running command: {e}")
        
        if i < len(demos):
            print("\nPress Enter to continue to next demo...")
            input()

def cleanup_demo():
    """Clean up the demo environment"""
    print("\n🧹 Cleaning up demo environment...")
    if os.path.exists("test_env"):
        shutil.rmtree("test_env")
    print("✅ Demo cleanup complete!")

if __name__ == "__main__":
    try:
        create_test_environment()
        run_demo_commands()
    finally:
        cleanup_demo()
    
    print("\n🎉 Demo completed! The PC Optimization Agent is ready to help optimize your PC!")
    print("\nTo use it on your real files:")
    print("  python optimizer.py --help")
    print("  python optimizer.py C:\\Your\\Directory --dry-run")