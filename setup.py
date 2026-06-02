"""
Quick setup script for the chatbot.
This script helps set up the virtual environment and install dependencies.
"""

import os
import sys
import subprocess
import platform

def run_command(command, description):
    """Run a command and return success status."""
    print(f"\n{description}...")
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✓ {description} completed successfully")
            return True
        else:
            print(f"✗ {description} failed")
            if result.stderr:
                print(f"  Error: {result.stderr}")
            return False
    except Exception as e:
        print(f"✗ {description} failed: {e}")
        return False

def main():
    """Main setup function."""
    print("=" * 60)
    print("MTBC Employee Handbook Chatbot - Setup")
    print("=" * 60)
    
    # Check Python version
    print("\nChecking Python version...")
    python_version = sys.version_info
    if python_version.major >= 3 and python_version.minor >= 8:
        print(f"✓ Python {python_version.major}.{python_version.minor} detected")
    else:
        print(f"✗ Python 3.8+ required (found {python_version.major}.{python_version.minor})")
        return 1
    
    # Determine OS
    is_windows = platform.system() == "Windows"
    is_mac = platform.system() == "Darwin"
    is_linux = platform.system() == "Linux"
    
    print(f"✓ OS: {platform.system()}")
    
    # Check if venv exists
    venv_path = "venv"
    if os.path.exists(venv_path):
        print(f"\n✓ Virtual environment already exists at {venv_path}")
        activate_choice = input("Activate existing environment? (y/n): ").lower()
        if activate_choice != 'y':
            return 0
    else:
        # Create virtual environment
        print(f"\nCreating virtual environment...")
        if run_command(f"{sys.executable} -m venv {venv_path}", "Virtual environment creation"):
            print(f"✓ Virtual environment created at {venv_path}")
        else:
            print(f"✗ Failed to create virtual environment")
            return 1
    
    # Determine pip command
    if is_windows:
        pip_cmd = f"{venv_path}\\Scripts\\pip"
        activate_cmd = f"{venv_path}\\Scripts\\activate.bat"
    else:
        pip_cmd = f"{venv_path}/bin/pip"
        activate_cmd = f"source {venv_path}/bin/activate"
    
    # Upgrade pip
    print("\nUpgrading pip...")
    run_command(f"{pip_cmd} install --upgrade pip", "Pip upgrade")
    
    # Install requirements
    if not run_command(f"{pip_cmd} install -r requirements.txt", "Requirements installation"):
        print("✗ Failed to install requirements")
        return 1
    
    print("\n" + "=" * 60)
    print("✓ Setup completed successfully!")
    print("=" * 60)
    
    print("\nNext steps:")
    if is_windows:
        print(f"\n1. Activate virtual environment:")
        print(f"   {activate_cmd}")
        print(f"\n2. Run tests:")
        print(f"   python test_chatbot.py")
        print(f"\n3. Run CLI chatbot:")
        print(f"   python chatbot.py")
        print(f"\n4. Or run web interface:")
        print(f"   streamlit run streamlit_app.py")
    else:
        print(f"\n1. Activate virtual environment:")
        print(f"   {activate_cmd}")
        print(f"\n2. Run tests:")
        print(f"   python test_chatbot.py")
        print(f"\n3. Run CLI chatbot:")
        print(f"   python chatbot.py")
        print(f"\n4. Or run web interface:")
        print(f"   streamlit run streamlit_app.py")
    
    print("\n" + "=" * 60)
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
