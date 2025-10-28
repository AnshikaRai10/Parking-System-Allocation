"""
Smart Parking Allocation System - Main Entry Point
==================================================

This is the main entry point for the Smart Parking Allocation System.
It provides options to run the system in different modes:
1. Command-line simulation mode
2. GUI dashboard mode
3. Performance testing mode

Usage:
    python main.py [mode]
    
Modes:
    - gui (default): Launch GUI dashboard
    - cli: Run command-line simulation
    - test: Run performance tests
    - help: Show help information
"""

import sys
import argparse
from parking_system import ParkingSystem, VehicleSimulator
from gui_dashboard import ParkingDashboard


def run_gui_mode():
    """Run the system in GUI mode"""
    print("🚗 Starting Smart Parking Allocation System - GUI Mode")
    print("=" * 60)
    
    try:
        dashboard = ParkingDashboard()
        dashboard.run()
    except Exception as e:
        print(f"Error starting GUI: {e}")
        print("Falling back to command-line mode...")
        run_cli_mode()


def run_interactive_mode():
    """Run the system in interactive real-time mode"""
    print("🚗 Starting Smart Parking Allocation System - Interactive Mode")
    print("=" * 60)
    
    try:
        from interactive_parking import InteractiveParkingSystem
        system = InteractiveParkingSystem()
        system.run()
    except Exception as e:
        print(f"Error starting interactive mode: {e}")
        print("Falling back to standard GUI mode...")
        run_gui_mode()


def run_realtime_mode():
    """Run the system in advanced real-time mode"""
    print("🚗 Starting Smart Parking Allocation System - Real-Time Mode")
    print("=" * 60)
    
    try:
        from real_time_parking import RealTimeParkingSystem
        system = RealTimeParkingSystem()
        system.run()
    except Exception as e:
        print(f"Error starting real-time mode: {e}")
        print("Falling back to interactive mode...")
        run_interactive_mode()


def run_cli_mode():
    """Run the system in command-line mode"""
    print("🚗 Starting Smart Parking Allocation System - CLI Mode")
    print("=" * 60)
    
    # Create parking system
    parking_system = ParkingSystem(total_slots=20)
    
    # Create and start simulator
    simulator = VehicleSimulator(parking_system)
    simulation_thread = simulator.start_simulation(duration_minutes=5)
    
    print("System started! Press Ctrl+C to stop...")
    print("\nSystem Status:")
    print("-" * 40)
    
    try:
        # Monitor system status
        import time
        while simulation_thread.is_alive():
            status = parking_system.get_system_status()
            print(f"\rSlots: {status['occupied_slots']}/{status['total_slots']} | "
                  f"Vehicles Served: {status['total_vehicles_served']} | "
                  f"Emergency: {status['emergency_vehicles_served']} | "
                  f"Avg Wait: {status['average_wait_time']:.1f}s", end="")
            time.sleep(2)
        
        print("\n\nSimulation completed!")
        
    except KeyboardInterrupt:
        print("\n\nShutting down parking system...")
        simulator.stop_simulation()
        parking_system.stop_system()
        print("System stopped successfully!")


def run_test_mode():
    """Run performance tests"""
    print("🧪 Starting Performance Tests")
    print("=" * 60)
    
    from datetime import datetime
    import time
    
    # Test 1: Basic functionality test
    print("Test 1: Basic Functionality")
    print("-" * 30)
    
    parking_system = ParkingSystem(total_slots=10)
    
    # Add some vehicles
    start_time = time.time()
    for i in range(5):
        parking_system.request_parking(f"TEST_{i:03d}", VehicleType.NORMAL)
    
    # Check status
    status = parking_system.get_system_status()
    print(f"✓ Added 5 vehicles")
    print(f"✓ Total slots: {status['total_slots']}")
    print(f"✓ FCFS queue size: {status['fcfs_queue_size']}")
    
    # Test 2: Priority handling test
    print("\nTest 2: Priority Handling")
    print("-" * 30)
    
    # Add emergency vehicle
    parking_system.request_parking("EMERGENCY_001", VehicleType.EMERGENCY)
    status = parking_system.get_system_status()
    print(f"✓ Emergency vehicle added")
    print(f"✓ Priority queue size: {status['priority_queue_size']}")
    
    # Test 3: Performance test
    print("\nTest 3: Performance Test")
    print("-" * 30)
    
    # Create larger system
    large_system = ParkingSystem(total_slots=50)
    simulator = VehicleSimulator(large_system)
    
    # Run short simulation
    start_time = time.time()
    simulation_thread = simulator.start_simulation(duration_minutes=1)
    simulation_thread.join()
    end_time = time.time()
    
    final_status = large_system.get_system_status()
    print(f"✓ Simulation completed in {end_time - start_time:.2f} seconds")
    print(f"✓ Total vehicles served: {final_status['total_vehicles_served']}")
    print(f"✓ Average wait time: {final_status['average_wait_time']:.2f} seconds")
    
    # Cleanup
    simulator.stop_simulation()
    large_system.stop_system()
    parking_system.stop_system()
    
    print("\n✅ All tests completed successfully!")


def show_help():
    """Show help information"""
    help_text = """
🚗 Smart Parking Allocation System
==================================

A comprehensive parking management system implementing OS scheduling algorithms.

USAGE:
    python main.py [mode]

MODES:
    realtime     Launch advanced real-time interactive system (default)
    interactive  Launch basic interactive system
    gui          Launch standard GUI dashboard
    cli          Run command-line simulation
    test         Run performance tests
    help         Show this help message

FEATURES:
    • FCFS scheduling for normal vehicles
    • Priority scheduling for emergency/VIP vehicles
    • Thread-safe operations with semaphores and mutex locks
    • Real-time GUI monitoring
    • SQLite data persistence
    • Performance analytics

EXAMPLES:
    python main.py              # Launch real-time interactive system (default)
    python main.py realtime     # Launch advanced real-time system
    python main.py interactive  # Launch basic interactive system
    python main.py gui          # Launch standard GUI dashboard
    python main.py cli          # Run command-line simulation
    python main.py test         # Run performance tests

TECHNOLOGIES:
    • Python 3.8+
    • tkinter (GUI)
    • SQLite3 (Database)
    • threading (Multithreading)
    • queue (Scheduling)

For more information, see README.md and algorithm_analysis.md
    """
    print(help_text)


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="Smart Parking Allocation System",
        add_help=False
    )
    parser.add_argument(
        'mode',
        nargs='?',
        default='realtime',
        choices=['realtime', 'interactive', 'gui', 'cli', 'test', 'help'],
        help='Mode to run the system in'
    )
    
    args = parser.parse_args()
    
    if args.mode == 'help':
        show_help()
    elif args.mode == 'realtime':
        run_realtime_mode()
    elif args.mode == 'interactive':
        run_interactive_mode()
    elif args.mode == 'gui':
        run_gui_mode()
    elif args.mode == 'cli':
        run_cli_mode()
    elif args.mode == 'test':
        run_test_mode()
    else:
        print(f"Unknown mode: {args.mode}")
        show_help()


if __name__ == "__main__":
    # Import VehicleType here to avoid circular imports
    from parking_system import VehicleType
    main()
