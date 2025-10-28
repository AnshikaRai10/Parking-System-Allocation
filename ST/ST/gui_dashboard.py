"""
GUI Dashboard for Smart Parking Allocation System
================================================

This module provides a comprehensive GUI interface for the parking system
using tkinter. It displays real-time parking status, statistics, and controls.

Features:
- Real-time slot status visualization
- System statistics display
- Manual vehicle addition/removal
- Queue status monitoring
- Performance metrics
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import threading
import time
from datetime import datetime
from parking_system import ParkingSystem, VehicleSimulator, VehicleType


class ParkingDashboard:
    """Main GUI dashboard for the parking system"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Smart Parking Allocation System - Dashboard")
        self.root.geometry("1200x800")
        self.root.configure(bg='#f0f0f0')
        
        # Initialize parking system
        self.parking_system = ParkingSystem(total_slots=20)
        self.parking_system.set_gui_callback(self.update_display)
        
        # Initialize simulator
        self.simulator = VehicleSimulator(self.parking_system)
        self.simulation_running = False
        
        # GUI update variables
        self.update_thread = None
        self.is_updating = True
        
        # Create GUI components
        self.create_widgets()
        self.setup_layout()
        
        # Start GUI update loop
        self.start_gui_updates()
    
    def create_widgets(self):
        """Create all GUI widgets"""
        # Main title
        self.title_label = tk.Label(
            self.root,
            text="🚗 Smart Parking Allocation System",
            font=("Arial", 20, "bold"),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        
        # Control panel
        self.control_frame = tk.LabelFrame(
            self.root,
            text="System Controls",
            font=("Arial", 12, "bold"),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        
        # Simulation controls
        self.start_sim_btn = tk.Button(
            self.control_frame,
            text="Start Simulation",
            command=self.start_simulation,
            bg='#27ae60',
            fg='white',
            font=("Arial", 10, "bold"),
            padx=20,
            pady=5
        )
        
        self.stop_sim_btn = tk.Button(
            self.control_frame,
            text="Stop Simulation",
            command=self.stop_simulation,
            bg='#e74c3c',
            fg='white',
            font=("Arial", 10, "bold"),
            padx=20,
            pady=5,
            state='disabled'
        )
        
        # Manual vehicle controls
        self.manual_frame = tk.LabelFrame(
            self.control_frame,
            text="Manual Vehicle Control",
            font=("Arial", 10, "bold"),
            bg='#f0f0f0'
        )
        
        self.vehicle_type_var = tk.StringVar(value="NORMAL")
        self.vehicle_type_combo = ttk.Combobox(
            self.manual_frame,
            textvariable=self.vehicle_type_var,
            values=["NORMAL", "EMERGENCY", "VIP", "MOTORCYCLE"],
            state="readonly",
            width=15
        )
        
        self.add_vehicle_btn = tk.Button(
            self.manual_frame,
            text="Add Vehicle",
            command=self.add_manual_vehicle,
            bg='#3498db',
            fg='white',
            font=("Arial", 9, "bold"),
            padx=15,
            pady=3
        )
        
        # Statistics panel
        self.stats_frame = tk.LabelFrame(
            self.root,
            text="System Statistics",
            font=("Arial", 12, "bold"),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        
        self.stats_text = tk.Text(
            self.stats_frame,
            height=8,
            width=50,
            font=("Courier", 10),
            bg='#ecf0f1',
            fg='#2c3e50'
        )
        
        # Parking slots visualization
        self.slots_frame = tk.LabelFrame(
            self.root,
            text="Parking Slots Status",
            font=("Arial", 12, "bold"),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        
        self.slots_canvas = tk.Canvas(
            self.slots_frame,
            width=800,
            height=300,
            bg='#ecf0f1',
            scrollregion=(0, 0, 800, 300)
        )
        
        # Scrollbar for slots canvas
        self.slots_scrollbar = ttk.Scrollbar(
            self.slots_frame,
            orient="vertical",
            command=self.slots_canvas.yview
        )
        self.slots_canvas.configure(yscrollcommand=self.slots_scrollbar.set)
        
        # Queue status
        self.queue_frame = tk.LabelFrame(
            self.root,
            text="Queue Status",
            font=("Arial", 12, "bold"),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        
        self.queue_text = tk.Text(
            self.queue_frame,
            height=6,
            width=60,
            font=("Courier", 9),
            bg='#ecf0f1',
            fg='#2c3e50'
        )
        
        # Log panel
        self.log_frame = tk.LabelFrame(
            self.root,
            text="System Log",
            font=("Arial", 12, "bold"),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        
        self.log_text = scrolledtext.ScrolledText(
            self.log_frame,
            height=8,
            width=80,
            font=("Courier", 9),
            bg='#2c3e50',
            fg='#ecf0f1'
        )
    
    def setup_layout(self):
        """Setup the layout of GUI components"""
        # Title
        self.title_label.pack(pady=10)
        
        # Control panel
        self.control_frame.pack(fill='x', padx=10, pady=5)
        
        # Simulation controls
        sim_controls = tk.Frame(self.control_frame, bg='#f0f0f0')
        sim_controls.pack(side='left', padx=10, pady=5)
        
        self.start_sim_btn.pack(side='left', padx=5)
        self.stop_sim_btn.pack(side='left', padx=5)
        
        # Manual vehicle controls
        self.manual_frame.pack(side='right', padx=10, pady=5)
        
        tk.Label(self.manual_frame, text="Vehicle Type:", bg='#f0f0f0').pack(side='left', padx=5)
        self.vehicle_type_combo.pack(side='left', padx=5)
        self.add_vehicle_btn.pack(side='left', padx=5)
        
        # Main content area
        main_frame = tk.Frame(self.root, bg='#f0f0f0')
        main_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Left panel (stats and queues)
        left_panel = tk.Frame(main_frame, bg='#f0f0f0')
        left_panel.pack(side='left', fill='both', expand=True)
        
        # Statistics
        self.stats_frame.pack(fill='x', pady=5)
        self.stats_text.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Queue status
        self.queue_frame.pack(fill='x', pady=5)
        self.queue_text.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Right panel (slots and log)
        right_panel = tk.Frame(main_frame, bg='#f0f0f0')
        right_panel.pack(side='right', fill='both', expand=True)
        
        # Parking slots
        self.slots_frame.pack(fill='both', expand=True, pady=5)
        
        slots_container = tk.Frame(self.slots_frame, bg='#f0f0f0')
        slots_container.pack(fill='both', expand=True, padx=5, pady=5)
        
        self.slots_canvas.pack(side='left', fill='both', expand=True)
        self.slots_scrollbar.pack(side='right', fill='y')
        
        # Log panel
        self.log_frame.pack(fill='x', pady=5)
        self.log_text.pack(fill='both', expand=True, padx=5, pady=5)
    
    def start_gui_updates(self):
        """Start the GUI update thread"""
        self.update_thread = threading.Thread(target=self.gui_update_loop, daemon=True)
        self.update_thread.start()
    
    def gui_update_loop(self):
        """Main GUI update loop"""
        while self.is_updating:
            try:
                self.root.after(0, self.update_display)
                time.sleep(1)  # Update every second
            except Exception as e:
                print(f"GUI update error: {e}")
                time.sleep(1)
    
    def update_display(self):
        """Update all display elements"""
        try:
            self.update_statistics()
            self.update_slots_display()
            self.update_queue_status()
        except Exception as e:
            self.log_message(f"Display update error: {e}")
    
    def update_statistics(self):
        """Update statistics display"""
        stats = self.parking_system.get_system_status()
        
        stats_text = f"""
╔══════════════════════════════════════════════════════════════╗
║                    SYSTEM STATISTICS                        ║
╠══════════════════════════════════════════════════════════════╣
║ Total Slots:           {stats['total_slots']:>3}                              ║
║ Occupied Slots:        {stats['occupied_slots']:>3}                              ║
║ Available Slots:       {stats['available_slots']:>3}                              ║
║ Total Vehicles Served: {stats['total_vehicles_served']:>3}                              ║
║ Emergency Vehicles:    {stats['emergency_vehicles_served']:>3}                              ║
║ Average Wait Time:     {stats['average_wait_time']:>6.2f} seconds                    ║
║ System Uptime:         {stats['system_uptime']:>6.1f} seconds                    ║
║ FCFS Queue Size:       {stats['fcfs_queue_size']:>3}                              ║
║ Priority Queue Size:   {stats['priority_queue_size']:>3}                              ║
╚══════════════════════════════════════════════════════════════╝
        """
        
        self.stats_text.delete(1.0, tk.END)
        self.stats_text.insert(1.0, stats_text)
    
    def update_slots_display(self):
        """Update parking slots visualization"""
        self.slots_canvas.delete("all")
        
        slot_details = self.parking_system.get_slot_details()
        slots_per_row = 5
        slot_width = 120
        slot_height = 60
        margin = 10
        
        for i, slot in enumerate(slot_details):
            row = i // slots_per_row
            col = i % slots_per_row
            
            x = col * (slot_width + margin) + margin
            y = row * (slot_height + margin) + margin
            
            # Determine slot color based on status
            if slot['is_occupied']:
                color = '#e74c3c'  # Red for occupied
                text_color = 'white'
                status_text = f"OCCUPIED\n{slot['vehicle_id']}\n{slot['vehicle_type']}"
            else:
                color = '#27ae60'  # Green for available
                text_color = 'white'
                status_text = f"AVAILABLE\nSlot {slot['slot_id']}"
            
            # Draw slot rectangle
            self.slots_canvas.create_rectangle(
                x, y, x + slot_width, y + slot_height,
                fill=color, outline='#2c3e50', width=2
            )
            
            # Draw slot text
            self.slots_canvas.create_text(
                x + slot_width/2, y + slot_height/2,
                text=status_text,
                fill=text_color,
                font=("Arial", 8, "bold"),
                justify='center'
            )
            
            # Draw slot number
            self.slots_canvas.create_text(
                x + 5, y + 5,
                text=f"#{slot['slot_id']}",
                fill=text_color,
                font=("Arial", 7, "bold"),
                anchor='nw'
            )
        
        # Update scroll region
        total_rows = (len(slot_details) + slots_per_row - 1) // slots_per_row
        self.slots_canvas.configure(scrollregion=(0, 0, 800, total_rows * (slot_height + margin) + margin))
    
    def update_queue_status(self):
        """Update queue status display"""
        stats = self.parking_system.get_system_status()
        
        queue_text = f"""
╔══════════════════════════════════════════════════════════════╗
║                      QUEUE STATUS                           ║
╠══════════════════════════════════════════════════════════════╣
║ FCFS Queue (Normal Vehicles):     {stats['fcfs_queue_size']:>3} vehicles              ║
║ Priority Queue (Emergency/VIP):   {stats['priority_queue_size']:>3} vehicles              ║
║                                                              ║
║ Scheduling Algorithm: FCFS + Priority                        ║
║ - Emergency vehicles get highest priority                    ║
║ - VIP vehicles get high priority                             ║
║ - Normal vehicles use FCFS                                   ║
║ - Motorcycles get lower priority                             ║
╚══════════════════════════════════════════════════════════════╝
        """
        
        self.queue_text.delete(1.0, tk.END)
        self.queue_text.insert(1.0, queue_text)
    
    def start_simulation(self):
        """Start the vehicle simulation"""
        if not self.simulation_running:
            self.simulation_thread = self.simulator.start_simulation(duration_minutes=10)
            self.simulation_running = True
            self.start_sim_btn.config(state='disabled')
            self.stop_sim_btn.config(state='normal')
            self.log_message("Vehicle simulation started")
    
    def stop_simulation(self):
        """Stop the vehicle simulation"""
        if self.simulation_running:
            self.simulator.stop_simulation()
            self.simulation_running = False
            self.start_sim_btn.config(state='normal')
            self.stop_sim_btn.config(state='disabled')
            self.log_message("Vehicle simulation stopped")
    
    def add_manual_vehicle(self):
        """Add a vehicle manually"""
        vehicle_type_str = self.vehicle_type_var.get()
        vehicle_type = VehicleType[vehicle_type_str]
        
        # Generate unique vehicle ID
        timestamp = datetime.now().strftime("%H%M%S")
        vehicle_id = f"MANUAL_{vehicle_type_str}_{timestamp}"
        
        # Add vehicle in a separate thread
        def add_vehicle():
            self.parking_system.request_parking(vehicle_id, vehicle_type)
            self.log_message(f"Manual vehicle {vehicle_id} ({vehicle_type_str}) added to queue")
        
        threading.Thread(target=add_vehicle, daemon=True).start()
    
    def log_message(self, message):
        """Add a message to the log"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"
        
        self.log_text.insert(tk.END, log_entry)
        self.log_text.see(tk.END)
        
        # Keep only last 100 lines
        lines = self.log_text.get(1.0, tk.END).split('\n')
        if len(lines) > 100:
            self.log_text.delete(1.0, f"{len(lines)-100}.0")
    
    def on_closing(self):
        """Handle window closing"""
        self.is_updating = False
        if self.simulation_running:
            self.stop_simulation()
        self.parking_system.stop_system()
        self.root.destroy()
    
    def run(self):
        """Start the GUI application"""
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.mainloop()


if __name__ == "__main__":
    # Create and run the dashboard
    dashboard = ParkingDashboard()
    dashboard.run()
