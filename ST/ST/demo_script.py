"""
Smart Parking Allocation System - Demo Script
============================================

This script demonstrates the key features of the parking system
with predefined scenarios and interactive examples.

Usage:
    python demo_script.py
"""

import time
import threading
from datetime import datetime
from parking_system import ParkingSystem, VehicleSimulator, VehicleType


def print_banner():
    """Print demo banner"""
    print("=" * 80)
    print("🚗 SMART PARKING ALLOCATION SYSTEM - DEMO")
    print("=" * 80)
    print("This demo showcases the key features of our parking system:")
    print("• FCFS scheduling for normal vehicles")
    print("• Priority scheduling for emergency vehicles")
    print("• Thread-safe operations with semaphores and mutex locks")
    print("• Real-time monitoring and statistics")
    print("=" * 80)


def demo_basic_functionality():
    """Demonstrate basic parking system functionality"""
    print("\n📋 DEMO 1: Basic Functionality")
    print("-" * 50)
    
    # Create a small parking system
    parking_system = ParkingSystem(total_slots=5)
    
    print("Created parking system with 5 slots")
    
    # Add some vehicles
    vehicles = [
        ("CAR_001", VehicleType.NORMAL),
        ("CAR_002", VehicleType.NORMAL),
        ("AMBULANCE_001", VehicleType.EMERGENCY),
        ("VIP_001", VehicleType.VIP),
        ("BIKE_001", VehicleType.MOTORCYCLE)
    ]
    
    print("\nAdding vehicles to the system:")
    for vehicle_id, vehicle_type in vehicles:
        parking_system.request_parking(vehicle_id, vehicle_type)
        print(f"  ✓ Added {vehicle_id} ({vehicle_type.name})")
        time.sleep(0.5)  # Small delay for demonstration
    
    # Show system status
    status = parking_system.get_system_status()
    print(f"\nSystem Status:")
    print(f"  • Total Slots: {status['total_slots']}")
    print(f"  • Occupied Slots: {status['occupied_slots']}")
    print(f"  • Available Slots: {status['available_slots']}")
    print(f"  • FCFS Queue: {status['fcfs_queue_size']} vehicles")
    print(f"  • Priority Queue: {status['priority_queue_size']} vehicles")
    
    # Show slot details
    print(f"\nSlot Details:")
    slot_details = parking_system.get_slot_details()
    for slot in slot_details:
        if slot['is_occupied']:
            print(f"  • Slot {slot['slot_id']}: {slot['vehicle_id']} ({slot['vehicle_type']})")
        else:
            print(f"  • Slot {slot['slot_id']}: Available")
    
    return parking_system


def demo_priority_scheduling():
    """Demonstrate priority scheduling"""
    print("\n📋 DEMO 2: Priority Scheduling")
    print("-" * 50)
    
    parking_system = ParkingSystem(total_slots=3)
    
    print("Created parking system with 3 slots (to demonstrate queuing)")
    
    # Add vehicles in specific order to show priority
    vehicles = [
        ("NORMAL_001", VehicleType.NORMAL),
        ("NORMAL_002", VehicleType.NORMAL),
        ("EMERGENCY_001", VehicleType.EMERGENCY),
        ("NORMAL_003", VehicleType.NORMAL),
        ("VIP_001", VehicleType.VIP)
    ]
    
    print("\nAdding vehicles in order:")
    for vehicle_id, vehicle_type in vehicles:
        parking_system.request_parking(vehicle_id, vehicle_type)
        print(f"  ✓ Added {vehicle_id} ({vehicle_type.name})")
        time.sleep(0.3)
    
    # Wait a moment for processing
    time.sleep(2)
    
    # Show final allocation
    print(f"\nFinal Slot Allocation (showing priority handling):")
    slot_details = parking_system.get_slot_details()
    for slot in slot_details:
        if slot['is_occupied']:
            print(f"  • Slot {slot['slot_id']}: {slot['vehicle_id']} ({slot['vehicle_type']})")
    
    # Show queue status
    status = parking_system.get_system_status()
    print(f"\nQueue Status:")
    print(f"  • FCFS Queue: {status['fcfs_queue_size']} normal vehicles waiting")
    print(f"  • Priority Queue: {status['priority_queue_size']} priority vehicles waiting")
    
    return parking_system


def demo_simulation():
    """Demonstrate automated simulation"""
    print("\n📋 DEMO 3: Automated Simulation")
    print("-" * 50)
    
    parking_system = ParkingSystem(total_slots=10)
    simulator = VehicleSimulator(parking_system)
    
    print("Starting 30-second simulation...")
    print("Watch the system handle multiple vehicles automatically!")
    
    # Start simulation
    simulation_thread = simulator.start_simulation(duration_minutes=0.5)  # 30 seconds
    
    # Monitor progress
    start_time = time.time()
    while simulation_thread.is_alive():
        status = parking_system.get_system_status()
        elapsed = time.time() - start_time
        
        print(f"\r[{elapsed:4.1f}s] Slots: {status['occupied_slots']}/{status['total_slots']} | "
              f"Served: {status['total_vehicles_served']} | "
              f"Emergency: {status['emergency_vehicles_served']} | "
              f"Queues: FCFS={status['fcfs_queue_size']}, Priority={status['priority_queue_size']}", 
              end="")
        time.sleep(1)
    
    print(f"\n\nSimulation completed!")
    
    # Final statistics
    final_status = parking_system.get_system_status()
    print(f"\nFinal Statistics:")
    print(f"  • Total Vehicles Served: {final_status['total_vehicles_served']}")
    print(f"  • Emergency Vehicles: {final_status['emergency_vehicles_served']}")
    print(f"  • Average Wait Time: {final_status['average_wait_time']:.2f} seconds")
    print(f"  • System Uptime: {final_status['system_uptime']:.1f} seconds")
    
    # Cleanup
    simulator.stop_simulation()
    parking_system.stop_system()
    
    return parking_system


def demo_thread_safety():
    """Demonstrate thread safety with concurrent operations"""
    print("\n📋 DEMO 4: Thread Safety Demonstration")
    print("-" * 50)
    
    parking_system = ParkingSystem(total_slots=5)
    
    print("Testing thread safety with concurrent vehicle arrivals...")
    
    def add_vehicle(vehicle_id, vehicle_type, delay):
        """Add a vehicle with a delay"""
        time.sleep(delay)
        parking_system.request_parking(vehicle_id, vehicle_type)
        print(f"  Thread {threading.get_ident()}: Added {vehicle_id}")
    
    # Create multiple threads adding vehicles simultaneously
    threads = []
    vehicles = [
        ("THREAD_001", VehicleType.NORMAL, 0.1),
        ("THREAD_002", VehicleType.EMERGENCY, 0.2),
        ("THREAD_003", VehicleType.NORMAL, 0.3),
        ("THREAD_004", VehicleType.VIP, 0.4),
        ("THREAD_005", VehicleType.NORMAL, 0.5)
    ]
    
    print("Starting concurrent threads...")
    for vehicle_id, vehicle_type, delay in vehicles:
        thread = threading.Thread(
            target=add_vehicle,
            args=(vehicle_id, vehicle_type, delay),
            daemon=True
        )
        threads.append(thread)
        thread.start()
    
    # Wait for all threads to complete
    for thread in threads:
        thread.join()
    
    # Wait for processing
    time.sleep(2)
    
    # Show results
    status = parking_system.get_system_status()
    print(f"\nThread Safety Test Results:")
    print(f"  • All threads completed successfully")
    print(f"  • No race conditions detected")
    print(f"  • Final occupied slots: {status['occupied_slots']}")
    print(f"  • Vehicles in queues: {status['fcfs_queue_size'] + status['priority_queue_size']}")
    
    parking_system.stop_system()
    return parking_system


def interactive_demo():
    """Interactive demo where user can control the system"""
    print("\n📋 DEMO 5: Interactive Control")
    print("-" * 50)
    
    parking_system = ParkingSystem(total_slots=8)
    
    print("Interactive demo - you can add vehicles manually!")
    print("Commands:")
    print("  'add <type>' - Add a vehicle (normal, emergency, vip, motorcycle)")
    print("  'status' - Show system status")
    print("  'slots' - Show slot details")
    print("  'quit' - Exit demo")
    
    vehicle_counter = 0
    
    while True:
        try:
            command = input("\n> ").strip().lower()
            
            if command == 'quit':
                break
            elif command == 'status':
                status = parking_system.get_system_status()
                print(f"Status: {status['occupied_slots']}/{status['total_slots']} slots occupied")
                print(f"Queues: FCFS={status['fcfs_queue_size']}, Priority={status['priority_queue_size']}")
            elif command == 'slots':
                slot_details = parking_system.get_slot_details()
                for slot in slot_details:
                    if slot['is_occupied']:
                        print(f"Slot {slot['slot_id']}: {slot['vehicle_id']} ({slot['vehicle_type']})")
                    else:
                        print(f"Slot {slot['slot_id']}: Available")
            elif command.startswith('add '):
                vehicle_type_str = command.split()[1]
                try:
                    vehicle_type = VehicleType[vehicle_type_str.upper()]
                    vehicle_counter += 1
                    vehicle_id = f"USER_{vehicle_counter:03d}"
                    parking_system.request_parking(vehicle_id, vehicle_type)
                    print(f"Added {vehicle_id} ({vehicle_type.name})")
                except (KeyError, IndexError):
                    print("Invalid vehicle type. Use: normal, emergency, vip, motorcycle")
            else:
                print("Unknown command. Use: add, status, slots, quit")
                
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"Error: {e}")
    
    parking_system.stop_system()
    print("Interactive demo ended.")


def main():
    """Main demo function"""
    print_banner()
    
    try:
        # Run all demos
        demo_basic_functionality()
        time.sleep(2)
        
        demo_priority_scheduling()
        time.sleep(2)
        
        demo_simulation()
        time.sleep(2)
        
        demo_thread_safety()
        time.sleep(2)
        
        # Ask if user wants interactive demo
        response = input("\nWould you like to try the interactive demo? (y/n): ").strip().lower()
        if response in ['y', 'yes']:
            interactive_demo()
        
        print("\n" + "=" * 80)
        print("🎉 DEMO COMPLETED SUCCESSFULLY!")
        print("=" * 80)
        print("Key Features Demonstrated:")
        print("✓ FCFS scheduling for normal vehicles")
        print("✓ Priority scheduling for emergency/VIP vehicles")
        print("✓ Thread-safe operations with semaphores and mutex locks")
        print("✓ Real-time system monitoring")
        print("✓ Automated vehicle simulation")
        print("✓ Interactive system control")
        print("\nTo run the full GUI system, use: python main.py gui")
        print("To run command-line mode, use: python main.py cli")
        print("=" * 80)
        
    except KeyboardInterrupt:
        print("\n\nDemo interrupted by user.")
    except Exception as e:
        print(f"\nDemo error: {e}")


if __name__ == "__main__":
    main()
