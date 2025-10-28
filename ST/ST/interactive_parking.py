"""
Interactive Real-Time Parking System
===================================

This module provides an enhanced real-time parking system where users can
interactively add their vehicles and see immediate results.

Features:
- Real-time vehicle addition
- Live system updates
- User-friendly interface
- Immediate feedback
- Vehicle tracking
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import threading
import time
from datetime import datetime
from parking_system import ParkingSystem, VehicleType
import random


class InteractiveParkingSystem:
    """Enhanced parking system with real-time user interaction"""
    
    def __init__(self):
        self.parking_system = ParkingSystem(total_slots=15)
        self.parking_system.set_gui_callback(self.update_display)
        
        # User vehicle tracking
        self.user_vehicles = {}  # Track user's vehicles
        self.vehicle_counter = 0
        
        # Create GUI
        self.setup_gui()
        
        # Start real-time updates
        self.start_real_time_updates()
    
    def setup_gui(self):
        """Setup the interactive GUI"""
        self.root = tk.Tk()
        self.root.title("🚗 Interactive Real-Time Parking System")
        self.root.geometry("1000x700")
        self.root.configure(bg='#f0f0f0')
        
        # Main title
        title_frame = tk.Frame(self.root, bg='#2c3e50', height=60)
        title_frame.pack(fill='x', padx=10, pady=5)
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(
            title_frame,
            text="🚗 Interactive Real-Time Parking System",
            font=("Arial", 18, "bold"),
            bg='#2c3e50',
            fg='white'
        )
        title_label.pack(expand=True)
        
        # User control panel
        self.create_user_controls()
        
        # System status panel
        self.create_status_panel()
        
        # Parking slots visualization
        self.create_slots_panel()
        
        # User vehicles tracking
        self.create_user_vehicles_panel()
        
        # System log
        self.create_log_panel()
    
    def create_user_controls(self):
        """Create user control panel"""
        control_frame = tk.LabelFrame(
            self.root,
            text="🎮 Add Your Vehicle",
            font=("Arial", 12, "bold"),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        control_frame.pack(fill='x', padx=10, pady=5)
        
        # Vehicle type selection
        type_frame = tk.Frame(control_frame, bg='#f0f0f0')
        type_frame.pack(fill='x', padx=10, pady=5)
        
        tk.Label(type_frame, text="Vehicle Type:", font=("Arial", 10, "bold"), bg='#f0f0f0').pack(side='left')
        
        self.vehicle_type_var = tk.StringVar(value="NORMAL")
        self.vehicle_type_combo = ttk.Combobox(
            type_frame,
            textvariable=self.vehicle_type_var,
            values=["NORMAL", "EMERGENCY", "VIP", "MOTORCYCLE"],
            state="readonly",
            width=15
        )
        self.vehicle_type_combo.pack(side='left', padx=10)
        
        # Vehicle ID input
        id_frame = tk.Frame(control_frame, bg='#f0f0f0')
        id_frame.pack(fill='x', padx=10, pady=5)
        
        tk.Label(id_frame, text="Vehicle ID:", font=("Arial", 10, "bold"), bg='#f0f0f0').pack(side='left')
        
        self.vehicle_id_var = tk.StringVar()
        self.vehicle_id_entry = tk.Entry(
            id_frame,
            textvariable=self.vehicle_id_var,
            width=20,
            font=("Arial", 10)
        )
        self.vehicle_id_entry.pack(side='left', padx=10)
        
        # Auto-generate ID button
        auto_id_btn = tk.Button(
            id_frame,
            text="Auto ID",
            command=self.generate_vehicle_id,
            bg='#3498db',
            fg='white',
            font=("Arial", 9, "bold"),
            padx=10
        )
        auto_id_btn.pack(side='left', padx=5)
        
        # Add vehicle button
        add_btn = tk.Button(
            control_frame,
            text="🚗 Add My Vehicle",
            command=self.add_user_vehicle,
            bg='#27ae60',
            fg='white',
            font=("Arial", 12, "bold"),
            padx=20,
            pady=8
        )
        add_btn.pack(pady=10)
        
        # Quick actions
        quick_frame = tk.Frame(control_frame, bg='#f0f0f0')
        quick_frame.pack(fill='x', padx=10, pady=5)
        
        tk.Label(quick_frame, text="Quick Actions:", font=("Arial", 10, "bold"), bg='#f0f0f0').pack(side='left')
        
        emergency_btn = tk.Button(
            quick_frame,
            text="🚨 Emergency",
            command=lambda: self.quick_add_vehicle(VehicleType.EMERGENCY),
            bg='#e74c3c',
            fg='white',
            font=("Arial", 9, "bold"),
            padx=10
        )
        emergency_btn.pack(side='left', padx=5)
        
        vip_btn = tk.Button(
            quick_frame,
            text="👑 VIP",
            command=lambda: self.quick_add_vehicle(VehicleType.VIP),
            bg='#f39c12',
            fg='white',
            font=("Arial", 9, "bold"),
            padx=10
        )
        vip_btn.pack(side='left', padx=5)
    
    def create_status_panel(self):
        """Create system status panel"""
        status_frame = tk.LabelFrame(
            self.root,
            text="📊 System Status",
            font=("Arial", 12, "bold"),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        status_frame.pack(fill='x', padx=10, pady=5)
        
        # Status display
        self.status_text = tk.Text(
            status_frame,
            height=6,
            width=80,
            font=("Courier", 10),
            bg='#ecf0f1',
            fg='#2c3e50'
        )
        self.status_text.pack(fill='both', expand=True, padx=5, pady=5)
    
    def create_slots_panel(self):
        """Create parking slots visualization"""
        slots_frame = tk.LabelFrame(
            self.root,
            text="🅿️ Parking Slots (Real-Time)",
            font=("Arial", 12, "bold"),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        slots_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Canvas for slots
        self.slots_canvas = tk.Canvas(
            slots_frame,
            width=800,
            height=200,
            bg='#ecf0f1',
            scrollregion=(0, 0, 800, 200)
        )
        self.slots_canvas.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(slots_frame, orient="horizontal", command=self.slots_canvas.xview)
        scrollbar.pack(fill='x')
        self.slots_canvas.configure(xscrollcommand=scrollbar.set)
    
    def create_user_vehicles_panel(self):
        """Create user vehicles tracking panel"""
        user_frame = tk.LabelFrame(
            self.root,
            text="👤 Your Vehicles",
            font=("Arial", 12, "bold"),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        user_frame.pack(fill='x', padx=10, pady=5)
        
        # User vehicles list
        self.user_vehicles_text = tk.Text(
            user_frame,
            height=4,
            width=80,
            font=("Courier", 9),
            bg='#ecf0f1',
            fg='#2c3e50'
        )
        self.user_vehicles_text.pack(fill='both', expand=True, padx=5, pady=5)
    
    def create_log_panel(self):
        """Create system log panel"""
        log_frame = tk.LabelFrame(
            self.root,
            text="📝 System Log",
            font=("Arial", 12, "bold"),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        log_frame.pack(fill='x', padx=10, pady=5)
        
        # Log display
        self.log_text = tk.Text(
            log_frame,
            height=6,
            width=80,
            font=("Courier", 9),
            bg='#2c3e50',
            fg='#ecf0f1'
        )
        self.log_text.pack(fill='both', expand=True, padx=5, pady=5)
    
    def generate_vehicle_id(self):
        """Generate a unique vehicle ID"""
        self.vehicle_counter += 1
        timestamp = datetime.now().strftime("%H%M%S")
        vehicle_id = f"USER_{timestamp}_{self.vehicle_counter:03d}"
        self.vehicle_id_var.set(vehicle_id)
    
    def add_user_vehicle(self):
        """Add user's vehicle to the system"""
        vehicle_id = self.vehicle_id_var.get().strip()
        vehicle_type_str = self.vehicle_type_var.get()
        
        if not vehicle_id:
            messagebox.showerror("Error", "Please enter a vehicle ID or click 'Auto ID'")
            return
        
        try:
            vehicle_type = VehicleType[vehicle_type_str]
            
            # Add vehicle in a separate thread to avoid blocking GUI
            def add_vehicle_thread():
                success = self.parking_system.request_parking(vehicle_id, vehicle_type)
                if success:
                    # Track user's vehicle
                    self.user_vehicles[vehicle_id] = {
                        'type': vehicle_type,
                        'added_time': datetime.now(),
                        'status': 'In Queue'
                    }
                    self.log_message(f"✅ Your vehicle {vehicle_id} ({vehicle_type.name}) added to system!")
                else:
                    self.log_message(f"❌ Failed to add vehicle {vehicle_id}")
            
            threading.Thread(target=add_vehicle_thread, daemon=True).start()
            
            # Clear the input
            self.vehicle_id_var.set("")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to add vehicle: {e}")
    
    def quick_add_vehicle(self, vehicle_type):
        """Quickly add a vehicle of specific type"""
        self.vehicle_type_var.set(vehicle_type.name)
        self.generate_vehicle_id()
        self.add_user_vehicle()
    
    def start_real_time_updates(self):
        """Start real-time GUI updates"""
        def update_loop():
            while True:
                try:
                    self.root.after(0, self.update_display)
                    time.sleep(1)  # Update every second
                except:
                    break
        
        threading.Thread(target=update_loop, daemon=True).start()
    
    def update_display(self):
        """Update all display elements"""
        try:
            self.update_status()
            self.update_slots()
            self.update_user_vehicles()
        except Exception as e:
            self.log_message(f"Update error: {e}")
    
    def update_status(self):
        """Update system status display"""
        status = self.parking_system.get_system_status()
        
        status_text = f"""
╔══════════════════════════════════════════════════════════════╗
║                    REAL-TIME SYSTEM STATUS                  ║
╠══════════════════════════════════════════════════════════════╣
║ Total Slots:           {status['total_slots']:>3}                              ║
║ Occupied Slots:        {status['occupied_slots']:>3}                              ║
║ Available Slots:       {status['available_slots']:>3}                              ║
║ Total Vehicles Served: {status['total_vehicles_served']:>3}                              ║
║ Emergency Vehicles:    {status['emergency_vehicles_served']:>3}                              ║
║ Average Wait Time:     {status['average_wait_time']:>6.2f} seconds                    ║
║ FCFS Queue:            {status['fcfs_queue_size']:>3} vehicles                        ║
║ Priority Queue:        {status['priority_queue_size']:>3} vehicles                        ║
║ System Uptime:         {status['system_uptime']:>6.1f} seconds                    ║
╚══════════════════════════════════════════════════════════════╝
        """
        
        self.status_text.delete(1.0, tk.END)
        self.status_text.insert(1.0, status_text)
    
    def update_slots(self):
        """Update parking slots visualization"""
        self.slots_canvas.delete("all")
        
        slot_details = self.parking_system.get_slot_details()
        slot_width = 100
        slot_height = 80
        margin = 10
        
        for i, slot in enumerate(slot_details):
            x = i * (slot_width + margin) + margin
            y = margin
            
            # Determine slot color and status
            if slot['is_occupied']:
                if slot['vehicle_id'] in self.user_vehicles:
                    color = '#9b59b6'  # Purple for user's vehicles
                    text_color = 'white'
                    status_text = f"YOUR VEHICLE\n{slot['vehicle_id']}\n{slot['vehicle_type']}"
                else:
                    color = '#e74c3c'  # Red for occupied
                    text_color = 'white'
                    status_text = f"OCCUPIED\n{slot['vehicle_id']}\n{slot['vehicle_type']}"
            else:
                color = '#27ae60'  # Green for available
                text_color = 'white'
                status_text = f"AVAILABLE\nSlot {slot['slot_id']}"
            
            # Draw slot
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
        total_width = len(slot_details) * (slot_width + margin) + margin
        self.slots_canvas.configure(scrollregion=(0, 0, total_width, slot_height + 2 * margin))
    
    def update_user_vehicles(self):
        """Update user vehicles tracking"""
        if not self.user_vehicles:
            self.user_vehicles_text.delete(1.0, tk.END)
            self.user_vehicles_text.insert(1.0, "No vehicles added yet. Use the controls above to add your vehicle!")
            return
        
        # Update vehicle statuses
        slot_details = self.parking_system.get_slot_details()
        for vehicle_id, vehicle_info in self.user_vehicles.items():
            # Check if vehicle is in a slot
            for slot in slot_details:
                if slot['vehicle_id'] == vehicle_id:
                    if slot['is_occupied']:
                        vehicle_info['status'] = f"Parked in Slot {slot['slot_id']}"
                        vehicle_info['slot_id'] = slot['slot_id']
                    break
            else:
                # Check if in queue
                status = self.parking_system.get_system_status()
                if status['fcfs_queue_size'] > 0 or status['priority_queue_size'] > 0:
                    vehicle_info['status'] = "Waiting in Queue"
                else:
                    vehicle_info['status'] = "Processing"
        
        # Display user vehicles
        vehicles_text = "Your Vehicles:\n" + "="*50 + "\n"
        for vehicle_id, info in self.user_vehicles.items():
            vehicles_text += f"🚗 {vehicle_id} ({info['type'].name})\n"
            vehicles_text += f"   Status: {info['status']}\n"
            vehicles_text += f"   Added: {info['added_time'].strftime('%H:%M:%S')}\n"
            vehicles_text += "-" * 30 + "\n"
        
        self.user_vehicles_text.delete(1.0, tk.END)
        self.user_vehicles_text.insert(1.0, vehicles_text)
    
    def log_message(self, message):
        """Add a message to the log"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"
        
        self.log_text.insert(tk.END, log_entry)
        self.log_text.see(tk.END)
        
        # Keep only last 50 lines
        lines = self.log_text.get(1.0, tk.END).split('\n')
        if len(lines) > 50:
            self.log_text.delete(1.0, f"{len(lines)-50}.0")
    
    def on_closing(self):
        """Handle window closing"""
        self.parking_system.stop_system()
        self.root.destroy()
    
    def run(self):
        """Start the interactive parking system"""
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.log_message("🚀 Interactive Parking System Started!")
        self.log_message("💡 Add your vehicle using the controls above")
        self.root.mainloop()


def main():
    """Main function to run the interactive parking system"""
    print("🚗 Starting Interactive Real-Time Parking System...")
    print("=" * 60)
    print("Features:")
    print("• Add your own vehicles in real-time")
    print("• See immediate slot allocation")
    print("• Track your vehicles' status")
    print("• Live system monitoring")
    print("=" * 60)
    
    try:
        system = InteractiveParkingSystem()
        system.run()
    except Exception as e:
        print(f"Error starting system: {e}")


if __name__ == "__main__":
    main()
