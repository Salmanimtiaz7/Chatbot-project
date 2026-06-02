"""
MTBC Employee Handbook Chatbot - Main Launcher
This script provides an interactive menu to choose how to run the chatbot.
"""

import os
import sys
import subprocess
import platform

def clear_screen():
    """Clear the terminal screen."""
    os.system('cls' if platform.system() == 'Windows' else 'clear')

def print_menu():
    """Print the main menu."""
    print("=" * 60)
    print("MTBC Employee Handbook Chatbot")
    print("=" * 60)
    print("\nHow would you like to run the chatbot?\n")
    print("1. Web Interface (Streamlit) - Recommended")
    print("2. Command Line Interface (CLI)")
    print("3. Run Tests")
    print("4. Setup / Install Dependencies")
    print("5. View Documentation")
    print("6. Exit")
    print("\n" + "=" * 60)

def run_streamlit():
    """Run the Streamlit web interface."""
    print("\nStarting Streamlit app...")
    print("Opening browser at http://localhost:8501\n")
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", "streamlit_app.py"])
    except Exception as e:
        print(f"Error running Streamlit: {e}")
        print("Make sure requirements are installed: pip install -r requirements.txt")
        input("Press Enter to continue...")

def run_cli():
    """Run the CLI chatbot."""
    print("\nStarting CLI Chatbot...\n")
    try:
        subprocess.run([sys.executable, "chatbot.py"])
    except Exception as e:
        print(f"Error running chatbot: {e}")
        print("Make sure requirements are installed: pip install -r requirements.txt")
        input("Press Enter to continue...")

def run_tests():
    """Run the test suite."""
    print("\nRunning tests...\n")
    try:
        subprocess.run([sys.executable, "test_chatbot.py"])
    except Exception as e:
        print(f"Error running tests: {e}")
        input("Press Enter to continue...")

def run_setup():
    """Run the setup script."""
    print("\nStarting setup...\n")
    try:
        subprocess.run([sys.executable, "setup.py"])
    except Exception as e:
        print(f"Error running setup: {e}")
        input("Press Enter to continue...")

def show_documentation():
    """Show documentation menu."""
    print("\n" + "=" * 60)
    print("Documentation")
    print("=" * 60)
    print("\n1. Quick Start Guide (QUICKSTART.md)")
    print("2. Full Documentation (README.md)")
    print("3. Back to Main Menu")
    print("\n" + "=" * 60)
    
    choice = input("Select option (1-3): ").strip()
    
    if choice == '1':
        print("\n" + "=" * 60)
        with open('QUICKSTART.md', 'r') as f:
            print(f.read())
        print("=" * 60)
        input("\nPress Enter to continue...")
    elif choice == '2':
        print("\n" + "=" * 60)
        with open('README.md', 'r') as f:
            content = f.read()
            # Print first 50 lines
            lines = content.split('\n')[:50]
            print('\n'.join(lines))
            print("\n... (see README.md for full documentation)")
        print("=" * 60)
        input("\nPress Enter to continue...")

def main():
    """Main menu loop."""
    while True:
        clear_screen()
        print_menu()
        
        choice = input("Enter your choice (1-6): ").strip()
        
        if choice == '1':
            run_streamlit()
        elif choice == '2':
            run_cli()
        elif choice == '3':
            run_tests()
        elif choice == '4':
            run_setup()
        elif choice == '5':
            show_documentation()
        elif choice == '6':
            print("\nThank you for using MTBC Employee Handbook Chatbot!")
            print("Goodbye!\n")
            sys.exit(0)
        else:
            print("\nInvalid choice. Please try again.")
            input("Press Enter to continue...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram terminated. Goodbye!")
        sys.exit(0)
