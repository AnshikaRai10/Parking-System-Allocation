"""
Smart Parking Allocation System Using Scheduling Algorithms
==========================================================

This system implements a parking allocation system using OS concepts:
- FCFS (First Come First Serve) scheduling for normal vehicles
- Priority scheduling for emergency vehicles
- Semaphores for slot management
- Mutex locks for thread synchronization
- Thread-based simulation where each car is a thread

Author: Smart Parking System
Date: 2024
"""

import threading
import queue
import time
import random
import sqlite3
from datetime import datetime
from enum import Enum
from dataclasses import dataclass
from typing import Optional, List
import tkinter as tk
from tkinter import ttk, messagebox
import json


class VehicleType(Enum):
    """Enumeration for different vehicle types with priorities"""
    EMERGENCY = 1  # Highest priority
    VIP = 2        # High priority
    NORMAL = 3     # Normal priority
    MOTORCYCLE = 4 # Lower priority


@dataclass
class Vehicle:
    """Data class representing a vehicle"""
    id: str
    vehicle_type: VehicleType
    arrival_time: datetime
    departure_time: Optional[datetime] = None
    assigned_slot: Optional[int] = None
    thread_id: Optional[int] = None


class ParkingSlot:
    """Represents a single parking slot"""
    
    def __init__(self, slot_id: int):
        self.slot_id = slot_id
        self.is_occupied = False
        self.vehicle: Optional[Vehicle] = None
        self.occupied_since: Optional[datetime] = None
        self.lock = threading.Lock()
    
    def occupy(self, vehicle: Vehicle) -> bool:
        """Attempt to occupy the slot with a vehicle"""
        with self.lock:
            if not self.is_occupied:
                self.is_occupied = True
                self.vehicle = vehicle
                self.occupied_since = datetime.now()
                vehicle.assigned_slot = self.slot_id
                return True
            return False
    
    def vacate(self) -> Optional[Vehicle]:
        """Vacate the slot and return the vehicle"""
        with self.lock:
            if self.is_occupied:
                vehicle = self.vehicle
                vehicle.departure_time = datetime.now()
                self.is_occupied = False
                self.vehicle = None
                self.occupied_since = None
                return vehicle
            return None


class ParkingSystem:
    """Main parking system class implementing scheduling algorithms"""
    
    def __init__(self, total_slots: int = 20):
        self.total_slots = total_slots
        self.slots = [ParkingSlot(i) for i in range(total_slots)]
        
        # Semaphore for available slots
        self.available_slots = threading.Semaphore(total_slots)
        
        # Mutex for critical sections
        self.system_lock = threading.Lock()
        
        # Queues for different scheduling algorithms
        self.fcfs_queue = queue.Queue()  # For normal vehicles
        self.priority_queue = queue.PriorityQueue()  # For emergency/VIP vehicles
        
        # Statistics tracking
        self.total_vehicles_served = 0
        self.emergency_vehicles_served = 0
        self.average_wait_time = 0.0
        self.system_start_time = datetime.now()
        
        # Database for persistence
        self.db_path = "parking_data.db"
        self.init_database()
        
        # GUI update callback
        self.gui_update_callback = None
        
        # System running flag
        self.is_running = True
        
        # Start the scheduler thread
        self.scheduler_thread = threading.Thread(target=self._scheduler_loop, daemon=True)
        self.scheduler_thread.start()
    
    def init_database(self):
        """Initialize SQLite database for data persistence"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS parking_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                vehicle_id TEXT NOT NULL,
                vehicle_type TEXT NOT NULL,
                arrival_time TEXT NOT NULL,
                departure_time TEXT,
                slot_id INTEGER,
                wait_time REAL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS system_stats (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                total_vehicles INTEGER DEFAULT 0,
                emergency_vehicles INTEGER DEFAULT 0,
                average_wait_time REAL DEFAULT 0.0,
                total_slots INTEGER DEFAULT 0,
                occupied_slots INTEGER DEFAULT 0,
                timestamp TEXT DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def set_gui_callback(self, callback):
        """Set callback function for GUI updates"""
        self.gui_update_callback = callback
    
    def _scheduler_loop(self):
        """Main scheduler loop that processes vehicles from queues"""
        while self.is_running:
            try:
                # Process priority queue first (emergency/VIP vehicles)
                if not self.priority_queue.empty():
                    priority, vehicle = self.priority_queue.get_nowait()
                    self._allocate_slot(vehicle)
                
                # Process FCFS queue for normal vehicles
                elif not self.fcfs_queue.empty():
                    vehicle = self.fcfs_queue.get_nowait()
                    self._allocate_slot(vehicle)
                
                time.sleep(0.1)  # Small delay to prevent busy waiting
                
            except queue.Empty:
                time.sleep(0.1)
            except Exception as e:
                print(f"Scheduler error: {e}")
                time.sleep(0.1)
    
    def _allocate_slot(self, vehicle: Vehicle):
        """Allocate a parking slot to a vehicle"""
        with self.system_lock:
            # Try to find an available slot
            for slot in self.slots:
                if slot.occupy(vehicle):
                    self.available_slots.acquire()  # Decrement semaphore
                    self.total_vehicles_served += 1
                    
                    if vehicle.vehicle_type == VehicleType.EMERGENCY:
                        self.emergency_vehicles_served += 1
                    
                    # Calculate wait time
                    wait_time = (datetime.now() - vehicle.arrival_time).total_seconds()
                    self._update_average_wait_time(wait_time)
                    
                    # Save to database
                    self._save_vehicle_record(vehicle, wait_time)
                    
                    # Update GUI if callback is set
                    if self.gui_update_callback:
                        self.gui_update_callback()
                    
                    print(f"Vehicle {vehicle.id} ({vehicle.vehicle_type.name}) assigned to slot {slot.slot_id}")
                    return True
            
            # If no slot available, put vehicle back in appropriate queue
            if vehicle.vehicle_type in [VehicleType.EMERGENCY, VehicleType.VIP]:
                self.priority_queue.put((vehicle.vehicle_type.value, vehicle))
            else:
                self.fcfs_queue.put(vehicle)
            
            return False
    
    def _update_average_wait_time(self, new_wait_time: float):
        """Update the running average wait time"""
        if self.total_vehicles_served == 1:
            self.average_wait_time = new_wait_time
        else:
            self.average_wait_time = ((self.average_wait_time * (self.total_vehicles_served - 1)) + new_wait_time) / self.total_vehicles_served
    
    def _save_vehicle_record(self, vehicle: Vehicle, wait_time: float):
        """Save vehicle record to database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO parking_records 
            (vehicle_id, vehicle_type, arrival_time, departure_time, slot_id, wait_time)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            vehicle.id,
            vehicle.vehicle_type.name,
            vehicle.arrival_time.isoformat(),
            vehicle.departure_time.isoformat() if vehicle.departure_time else None,
            vehicle.assigned_slot,
            wait_time
        ))
        
        conn.commit()
        conn.close()
    
    def request_parking(self, vehicle_id: str, vehicle_type: VehicleType) -> bool:
        """Request parking for a vehicle (called by vehicle threads)"""
        vehicle = Vehicle(
            id=vehicle_id,
            vehicle_type=vehicle_type,
            arrival_time=datetime.now(),
            thread_id=threading.get_ident()
        )
        
        # Add to appropriate queue based on priority
        if vehicle_type in [VehicleType.EMERGENCY, VehicleType.VIP]:
            self.priority_queue.put((vehicle_type.value, vehicle))
        else:
            self.fcfs_queue.put(vehicle)
        
        print(f"Vehicle {vehicle_id} ({vehicle_type.name}) added to queue")
        return True
    
    def release_parking(self, slot_id: int) -> bool:
        """Release a parking slot"""
        if 0 <= slot_id < len(self.slots):
            vehicle = self.slots[slot_id].vacate()
            if vehicle:
                self.available_slots.release()  # Increment semaphore
                
                # Update database with departure time
                self._update_departure_time(vehicle)
                
                # Update GUI if callback is set
                if self.gui_update_callback:
                    self.gui_update_callback()
                
                print(f"Vehicle {vehicle.id} left slot {slot_id}")
                return True
        return False
    
    def _update_departure_time(self, vehicle: Vehicle):
        """Update departure time in database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            UPDATE parking_records 
            SET departure_time = ?
            WHERE vehicle_id = ? AND slot_id = ?
        ''', (vehicle.departure_time.isoformat(), vehicle.id, vehicle.assigned_slot))
        
        conn.commit()
        conn.close()
    
    def get_system_status(self) -> dict:
        """Get current system status"""
        occupied_slots = sum(1 for slot in self.slots if slot.is_occupied)
        
        return {
            'total_slots': self.total_slots,
            'occupied_slots': occupied_slots,
            'available_slots': self.total_slots - occupied_slots,
            'total_vehicles_served': self.total_vehicles_served,
            'emergency_vehicles_served': self.emergency_vehicles_served,
            'average_wait_time': round(self.average_wait_time, 2),
            'fcfs_queue_size': self.fcfs_queue.qsize(),
            'priority_queue_size': self.priority_queue.qsize(),
            'system_uptime': (datetime.now() - self.system_start_time).total_seconds()
        }
    
    def get_slot_details(self) -> List[dict]:
        """Get detailed information about each slot"""
        slot_details = []
        for slot in self.slots:
            details = {
                'slot_id': slot.slot_id,
                'is_occupied': slot.is_occupied,
                'vehicle_id': slot.vehicle.id if slot.vehicle else None,
                'vehicle_type': slot.vehicle.vehicle_type.name if slot.vehicle else None,
                'occupied_since': slot.occupied_since.isoformat() if slot.occupied_since else None
            }
            slot_details.append(details)
        return slot_details
    
    def stop_system(self):
        """Stop the parking system"""
        self.is_running = False
        if self.scheduler_thread.is_alive():
            self.scheduler_thread.join(timeout=1.0)


class VehicleSimulator:
    """Simulates vehicles arriving and departing from the parking system"""
    
    def __init__(self, parking_system: ParkingSystem):
        self.parking_system = parking_system
        self.vehicle_threads = []
        self.is_running = False
    
    def start_simulation(self, duration_minutes: int = 10):
        """Start the vehicle simulation"""
        self.is_running = True
        simulation_thread = threading.Thread(
            target=self._simulation_loop,
            args=(duration_minutes,),
            daemon=True
        )
        simulation_thread.start()
        return simulation_thread
    
    def _simulation_loop(self, duration_minutes: int):
        """Main simulation loop"""
        end_time = time.time() + (duration_minutes * 60)
        vehicle_counter = 0
        
        while time.time() < end_time and self.is_running:
            # Random vehicle arrival
            if random.random() < 0.3:  # 30% chance of vehicle arrival each iteration
                vehicle_counter += 1
                vehicle_type = self._get_random_vehicle_type()
                vehicle_id = f"V{vehicle_counter:04d}"
                
                # Create vehicle thread
                vehicle_thread = threading.Thread(
                    target=self._vehicle_lifecycle,
                    args=(vehicle_id, vehicle_type),
                    daemon=True
                )
                vehicle_thread.start()
                self.vehicle_threads.append(vehicle_thread)
            
            # Random departure
            if random.random() < 0.1:  # 10% chance of departure each iteration
                self._random_departure()
            
            time.sleep(random.uniform(1, 3))  # Random interval between events
    
    def _get_random_vehicle_type(self) -> VehicleType:
        """Get a random vehicle type with weighted probabilities"""
        weights = [0.05, 0.1, 0.8, 0.05]  # Emergency, VIP, Normal, Motorcycle
        return random.choices(list(VehicleType), weights=weights)[0]
    
    def _vehicle_lifecycle(self, vehicle_id: str, vehicle_type: VehicleType):
        """Simulate a vehicle's lifecycle"""
        # Request parking
        self.parking_system.request_parking(vehicle_id, vehicle_type)
        
        # Simulate parking duration
        parking_duration = random.uniform(30, 300)  # 30 seconds to 5 minutes
        time.sleep(parking_duration)
        
        # Find and release the slot
        slot_details = self.parking_system.get_slot_details()
        for slot in slot_details:
            if slot['vehicle_id'] == vehicle_id:
                self.parking_system.release_parking(slot['slot_id'])
                break
    
    def _random_departure(self):
        """Randomly select a vehicle to depart"""
        slot_details = self.parking_system.get_slot_details()
        occupied_slots = [slot for slot in slot_details if slot['is_occupied']]
        
        if occupied_slots:
            random_slot = random.choice(occupied_slots)
            self.parking_system.release_parking(random_slot['slot_id'])
    
    def stop_simulation(self):
        """Stop the vehicle simulation"""
        self.is_running = False


if __name__ == "__main__":
    # Create parking system
    parking_system = ParkingSystem(total_slots=20)
    
    # Create and start simulator
    simulator = VehicleSimulator(parking_system)
    simulation_thread = simulator.start_simulation(duration_minutes=5)
    
    # Keep main thread alive
    try:
        simulation_thread.join()
    except KeyboardInterrupt:
        print("\nShutting down parking system...")
        simulator.stop_simulation()
        parking_system.stop_system()
