"""
Quick Launcher for Smart Parking System
======================================

Simple launcher script for easy access to different modes.
"""

import sys
import os

def main():
    """Quick launcher with menu"""
    print("🚗 Smart Parking Allocation System - Quick Launcher")
    print("=" * 60)
    print("Choose your preferred mode:")
    print()
    print("1. 🚀 Real-Time Interactive (Recommended)")
    print("   - Advanced tabbed interface")
    print("   - Real-time vehicle tracking")
    print("   - Live notifications")
    print()
    print("2. 🎮 Basic Interactive")
    print("   - Simple interface")
    print("   - Quick vehicle addition")
    print("   - Real-time monitoring")
    print()
    print("3. 📊 Standard GUI Dashboard")
    print("   - Comprehensive monitoring")
    print("   - System statistics")
    print("   - Automated simulation")
    print()
    print("4. 💻 Command-Line Mode")
    print("   - Console-based simulation")
    print("   - Performance monitoring")
    print()
    print("5. 🧪 Performance Tests")
    print("   - Automated testing")
    print("   - Benchmarking")
    print()
    print("6. 📖 Help & Documentation")
    print()
    print("0. Exit")
    print()
    
    while True:
        try:
            choice = input("Enter your choice (0-6): ").strip()
            
            if choice == '0':
                print("Goodbye! 👋")
                break
            elif choice == '1':
                print("🚀 Launching Real-Time Interactive System...")
                os.system("python main.py realtime")
                break
            elif choice == '2':
                print("🎮 Launching Basic Interactive System...")
                os.system("python main.py interactive")
                break
            elif choice == '3':
                print("📊 Launching Standard GUI Dashboard...")
                os.system("python main.py gui")
                break
            elif choice == '4':
                print("💻 Launching Command-Line Mode...")
                os.system("python main.py cli")
                break
            elif choice == '5':
                print("🧪 Running Performance Tests...")
                os.system("python main.py test")
                break
            elif choice == '6':
                print("📖 Showing Help...")
                os.system("python main.py help")
                break
            else:
                print("❌ Invalid choice. Please enter a number between 0-6.")
                
        except KeyboardInterrupt:
            print("\nGoodbye! 👋")
            break
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
