"""
Real-Time Interactive Parking System
===================================

Enhanced version with advanced user interaction features:
- Real-time vehicle addition and tracking
- Live notifications and alerts
- Vehicle departure simulation
- Performance monitoring
- Interactive slot management
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import threading
import time
from datetime import datetime, timedelta
from parking_system import ParkingSystem, VehicleType
import random


class RealTimeParkingSystem:
    """Advanced real-time parking system with enhanced user interaction"""
    
    def __init__(self):
        self.parking_system = ParkingSystem(total_slots=20)
        self.parking_system.set_gui_callback(self.update_display)
        
        # User vehicle tracking
        self.user_vehicles = {}
        self.vehicle_counter = 0
        self.notifications = []
        
        # Auto-simulation settings
        self.auto_simulation = False
        self.simulation_thread = None
        
        # Create enhanced GUI
        self.setup_enhanced_gui()
        
        # Start real-time updates
        self.start_real_time_updates()
    
    def setup_enhanced_gui(self):
        """Setup enhanced GUI with more features"""
        self.root = tk.Tk()
        self.root.title("🚗 Real-Time Interactive Parking System")
        self.root.geometry("1200x800")
        self.root.configure(bg='#f0f0f0')
        
        # Configure grid weights
        self.root.grid_rowconfigure(1, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
        
        # Create main sections
        self.create_header()
        self.create_main_content()
        self.create_footer()
    
    def create_header(self):
        """Create header with title and quick stats"""
        header_frame = tk.Frame(self.root, bg='#2c3e50', height=80)
        header_frame.grid(row=0, column=0, sticky='ew', padx=10, pady=5)
        header_frame.grid_propagate(False)
        
        # Title
        title_label = tk.Label(
            header_frame,
            text="🚗 Real-Time Interactive Parking System",
            font=("Arial", 20, "bold"),
            bg='#2c3e50',
            fg='white'
        )
        title_label.pack(side='left', padx=20, pady=20)
        
        # Quick stats
        self.quick_stats_frame = tk.Frame(header_frame, bg='#2c3e50')
        self.quick_stats_frame.pack(side='right', padx=20, pady=20)
        
        self.quick_stats_label = tk.Label(
            self.quick_stats_frame,
            text="Loading...",
            font=("Arial", 12, "bold"),
            bg='#2c3e50',
            fg='#ecf0f1'
        )
        self.quick_stats_label.pack()
    
    def create_main_content(self):
        """Create main content area with tabs"""
        # Create notebook for tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.grid(row=1, column=0, sticky='nsew', padx=10, pady=5)
        
        # Add vehicle tab
        self.create_add_vehicle_tab()
        
        # Monitor tab
        self.create_monitor_tab()
        
        # My vehicles tab
        self.create_my_vehicles_tab()
        
        # System log tab
        self.create_log_tab()
    
    def create_add_vehicle_tab(self):
        """Create add vehicle tab"""
        add_frame = ttk.Frame(self.notebook)
        self.notebook.add(add_frame, text="🚗 Add Vehicle")
        
        # Vehicle form
        form_frame = tk.LabelFrame(
            add_frame,
            text="Vehicle Information",
            font=("Arial", 12, "bold"),
            bg='#f0f0f0'
        )
        form_frame.pack(fill='x', padx=20, pady=20)
        
        # Vehicle type
        type_frame = tk.Frame(form_frame, bg='#f0f0f0')
        type_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(type_frame, text="Vehicle Type:", font=("Arial", 11, "bold"), bg='#f0f0f0').pack(side='left')
        
        self.vehicle_type_var = tk.StringVar(value="NORMAL")
        self.vehicle_type_combo = ttk.Combobox(
            type_frame,
            textvariable=self.vehicle_type_var,
            values=["NORMAL", "EMERGENCY", "VIP", "MOTORCYCLE"],
            state="readonly",
            width=20
        )
        self.vehicle_type_combo.pack(side='left', padx=20)
        
        # Vehicle ID
        id_frame = tk.Frame(form_frame, bg='#f0f0f0')
        id_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(id_frame, text="Vehicle ID:", font=("Arial", 11, "bold"), bg='#f0f0f0').pack(side='left')
        
        self.vehicle_id_var = tk.StringVar()
        self.vehicle_id_entry = tk.Entry(
            id_frame,
            textvariable=self.vehicle_id_var,
            width=25,
            font=("Arial", 11)
        )
        self.vehicle_id_entry.pack(side='left', padx=20)
        
        # Auto ID button
        auto_id_btn = tk.Button(
            id_frame,
            text="🎲 Auto ID",
            command=self.generate_vehicle_id,
            bg='#3498db',
            fg='white',
            font=("Arial", 10, "bold"),
            padx=15
        )
        auto_id_btn.pack(side='left', padx=10)
        
        # Add vehicle button
        add_btn = tk.Button(
            form_frame,
            text="🚗 Add My Vehicle",
            command=self.add_user_vehicle,
            bg='#27ae60',
            fg='white',
            font=("Arial", 14, "bold"),
            padx=30,
            pady=10
        )
        add_btn.pack(pady=20)
        
        # Quick actions
        quick_frame = tk.LabelFrame(
            add_frame,
            text="Quick Actions",
            font=("Arial", 12, "bold"),
            bg='#f0f0f0'
        )
        quick_frame.pack(fill='x', padx=20, pady=10)
        
        quick_buttons_frame = tk.Frame(quick_frame, bg='#f0f0f0')
        quick_buttons_frame.pack(pady=15)
        
        emergency_btn = tk.Button(
            quick_buttons_frame,
            text="🚨 Emergency Vehicle",
            command=lambda: self.quick_add_vehicle(VehicleType.EMERGENCY),
            bg='#e74c3c',
            fg='white',
            font=("Arial", 11, "bold"),
            padx=20,
            pady=8
        )
        emergency_btn.pack(side='left', padx=10)
        
        vip_btn = tk.Button(
            quick_buttons_frame,
            text="👑 VIP Vehicle",
            command=lambda: self.quick_add_vehicle(VehicleType.VIP),
            bg='#f39c12',
            fg='white',
            font=("Arial", 11, "bold"),
            padx=20,
            pady=8
        )
        vip_btn.pack(side='left', padx=10)
        
        motorcycle_btn = tk.Button(
            quick_buttons_frame,
            text="🏍️ Motorcycle",
            command=lambda: self.quick_add_vehicle(VehicleType.MOTORCYCLE),
            bg='#9b59b6',
            fg='white',
            font=("Arial", 11, "bold"),
            padx=20,
            pady=8
        )
        motorcycle_btn.pack(side='left', padx=10)
    
    def create_monitor_tab(self):
        """Create system monitoring tab"""
        monitor_frame = ttk.Frame(self.notebook)
        self.notebook.add(monitor_frame, text="📊 Monitor")
        
        # System status
        status_frame = tk.LabelFrame(
            monitor_frame,
            text="System Status",
            font=("Arial", 12, "bold"),
            bg='#f0f0f0'
        )
        status_frame.pack(fill='x', padx=20, pady=10)
        
        self.status_text = tk.Text(
            status_frame,
            height=8,
            width=80,
            font=("Courier", 10),
            bg='#ecf0f1',
            fg='#2c3e50'
        )
        self.status_text.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Parking slots
        slots_frame = tk.LabelFrame(
            monitor_frame,
            text="Parking Slots (Real-Time)",
            font=("Arial", 12, "bold"),
            bg='#f0f0f0'
        )
        slots_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Canvas with scrollbar
        canvas_frame = tk.Frame(slots_frame, bg='#f0f0f0')
        canvas_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        self.slots_canvas = tk.Canvas(
            canvas_frame,
            bg='#ecf0f1',
            scrollregion=(0, 0, 1000, 300)
        )
        
        h_scrollbar = ttk.Scrollbar(canvas_frame, orient="horizontal", command=self.slots_canvas.xview)
        v_scrollbar = ttk.Scrollbar(canvas_frame, orient="vertical", command=self.slots_canvas.yview)
        
        self.slots_canvas.configure(xscrollcommand=h_scrollbar.set, yscrollcommand=v_scrollbar.set)
        
        self.slots_canvas.pack(side='left', fill='both', expand=True)
        v_scrollbar.pack(side='right', fill='y')
        h_scrollbar.pack(side='bottom', fill='x')
    
    def create_my_vehicles_tab(self):
        """Create my vehicles tracking tab"""
        my_vehicles_frame = ttk.Frame(self.notebook)
        self.notebook.add(my_vehicles_frame, text="👤 My Vehicles")
        
        # Vehicle list
        vehicles_frame = tk.LabelFrame(
            my_vehicles_frame,
            text="Your Vehicles",
            font=("Arial", 12, "bold"),
            bg='#f0f0f0'
        )
        vehicles_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Treeview for vehicle list
        columns = ('ID', 'Type', 'Status', 'Slot', 'Added Time', 'Duration')
        self.vehicles_tree = ttk.Treeview(vehicles_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.vehicles_tree.heading(col, text=col)
            self.vehicles_tree.column(col, width=120)
        
        # Scrollbar for treeview
        tree_scrollbar = ttk.Scrollbar(vehicles_frame, orient="vertical", command=self.vehicles_tree.yview)
        self.vehicles_tree.configure(yscrollcommand=tree_scrollbar.set)
        
        self.vehicles_tree.pack(side='left', fill='both', expand=True, padx=10, pady=10)
        tree_scrollbar.pack(side='right', fill='y')
        
        # Vehicle actions
        actions_frame = tk.Frame(my_vehicles_frame, bg='#f0f0f0')
        actions_frame.pack(fill='x', padx=20, pady=10)
        
        remove_btn = tk.Button(
            actions_frame,
            text="🚪 Remove Selected Vehicle",
            command=self.remove_selected_vehicle,
            bg='#e74c3c',
            fg='white',
            font=("Arial", 11, "bold"),
            padx=20
        )
        remove_btn.pack(side='left', padx=10)
        
        refresh_btn = tk.Button(
            actions_frame,
            text="🔄 Refresh",
            command=self.refresh_vehicles,
            bg='#3498db',
            fg='white',
            font=("Arial", 11, "bold"),
            padx=20
        )
        refresh_btn.pack(side='left', padx=10)
    
    def create_log_tab(self):
        """Create system log tab"""
        log_frame = ttk.Frame(self.notebook)
        self.notebook.add(log_frame, text="📝 Log")
        
        # Log display
        log_display_frame = tk.LabelFrame(
            log_frame,
            text="System Log",
            font=("Arial", 12, "bold"),
            bg='#f0f0f0'
        )
        log_display_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        self.log_text = tk.Text(
            log_display_frame,
            font=("Courier", 10),
            bg='#2c3e50',
            fg='#ecf0f1',
            wrap='word'
        )
        
        log_scrollbar = ttk.Scrollbar(log_display_frame, orient="vertical", command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=log_scrollbar.set)
        
        self.log_text.pack(side='left', fill='both', expand=True, padx=10, pady=10)
        log_scrollbar.pack(side='right', fill='y')
        
        # Log controls
        log_controls_frame = tk.Frame(log_frame, bg='#f0f0f0')
        log_controls_frame.pack(fill='x', padx=20, pady=10)
        
        clear_log_btn = tk.Button(
            log_controls_frame,
            text="🗑️ Clear Log",
            command=self.clear_log,
            bg='#95a5a6',
            fg='white',
            font=("Arial", 10, "bold"),
            padx=15
        )
        clear_log_btn.pack(side='left', padx=10)
    
    def create_footer(self):
        """Create footer with notifications"""
        footer_frame = tk.Frame(self.root, bg='#34495e', height=60)
        footer_frame.grid(row=2, column=0, sticky='ew', padx=10, pady=5)
        footer_frame.grid_propagate(False)
        
        # Notifications
        self.notification_label = tk.Label(
            footer_frame,
            text="System Ready - Add your vehicle to get started!",
            font=("Arial", 11, "bold"),
            bg='#34495e',
            fg='#ecf0f1'
        )
        self.notification_label.pack(expand=True)
    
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
            
            # Add vehicle in a separate thread
            def add_vehicle_thread():
                success = self.parking_system.request_parking(vehicle_id, vehicle_type)
                if success:
                    # Track user's vehicle
                    self.user_vehicles[vehicle_id] = {
                        'type': vehicle_type,
                        'added_time': datetime.now(),
                        'status': 'In Queue',
                        'slot_id': None
                    }
                    self.show_notification(f"✅ Vehicle {vehicle_id} added successfully!")
                    self.log_message(f"Vehicle {vehicle_id} ({vehicle_type.name}) added to system")
                else:
                    self.show_notification(f"❌ Failed to add vehicle {vehicle_id}")
                    self.log_message(f"Failed to add vehicle {vehicle_id}")
            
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
    
    def remove_selected_vehicle(self):
        """Remove selected vehicle from the system"""
        selection = self.vehicles_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a vehicle to remove")
            return
        
        item = self.vehicles_tree.item(selection[0])
        vehicle_id = item['values'][0]
        
        if vehicle_id in self.user_vehicles:
            vehicle_info = self.user_vehicles[vehicle_id]
            if vehicle_info['slot_id'] is not None:
                # Release the slot
                self.parking_system.release_parking(vehicle_info['slot_id'])
                self.show_notification(f"🚪 Vehicle {vehicle_id} removed from slot {vehicle_info['slot_id']}")
                self.log_message(f"Vehicle {vehicle_id} removed from system")
            else:
                # Remove from queue (simplified - in real system would need queue management)
                self.show_notification(f"🚪 Vehicle {vehicle_id} removed from queue")
                self.log_message(f"Vehicle {vehicle_id} removed from queue")
            
            del self.user_vehicles[vehicle_id]
            self.refresh_vehicles()
    
    def refresh_vehicles(self):
        """Refresh the vehicles display"""
        # Clear existing items
        for item in self.vehicles_tree.get_children():
            self.vehicles_tree.delete(item)
        
        # Add current vehicles
        for vehicle_id, info in self.user_vehicles.items():
            duration = datetime.now() - info['added_time']
            duration_str = str(duration).split('.')[0]  # Remove microseconds
            
            self.vehicles_tree.insert('', 'end', values=(
                vehicle_id,
                info['type'].name,
                info['status'],
                info['slot_id'] or 'N/A',
                info['added_time'].strftime('%H:%M:%S'),
                duration_str
            ))
    
    def clear_log(self):
        """Clear the system log"""
        self.log_text.delete(1.0, tk.END)
        self.log_message("Log cleared")
    
    def show_notification(self, message):
        """Show notification in footer"""
        self.notification_label.config(text=message)
        # Auto-clear after 3 seconds
        self.root.after(3000, lambda: self.notification_label.config(
            text="System Ready - Add your vehicle to get started!"
        ))
    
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
            self.update_quick_stats()
            self.update_status()
            self.update_slots()
            self.update_vehicles()
        except Exception as e:
            self.log_message(f"Update error: {e}")
    
    def update_quick_stats(self):
        """Update quick stats in header"""
        status = self.parking_system.get_system_status()
        stats_text = f"Slots: {status['occupied_slots']}/{status['total_slots']} | " \
                    f"Served: {status['total_vehicles_served']} | " \
                    f"Your Vehicles: {len(self.user_vehicles)}"
        self.quick_stats_label.config(text=stats_text)
    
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
║ Your Vehicles:         {len(self.user_vehicles):>3} vehicles                        ║
╚══════════════════════════════════════════════════════════════╝
        """
        
        self.status_text.delete(1.0, tk.END)
        self.status_text.insert(1.0, status_text)
    
    def update_slots(self):
        """Update parking slots visualization"""
        self.slots_canvas.delete("all")
        
        slot_details = self.parking_system.get_slot_details()
        slot_width = 120
        slot_height = 100
        margin = 15
        slots_per_row = 5
        
        for i, slot in enumerate(slot_details):
            row = i // slots_per_row
            col = i % slots_per_row
            
            x = col * (slot_width + margin) + margin
            y = row * (slot_height + margin) + margin
            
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
                font=("Arial", 9, "bold"),
                justify='center'
            )
            
            # Draw slot number
            self.slots_canvas.create_text(
                x + 5, y + 5,
                text=f"#{slot['slot_id']}",
                fill=text_color,
                font=("Arial", 8, "bold"),
                anchor='nw'
            )
        
        # Update scroll region
        total_rows = (len(slot_details) + slots_per_row - 1) // slots_per_row
        total_width = slots_per_row * (slot_width + margin) + margin
        total_height = total_rows * (slot_height + margin) + margin
        self.slots_canvas.configure(scrollregion=(0, 0, total_width, total_height))
    
    def update_vehicles(self):
        """Update user vehicles tracking"""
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
        
        # Refresh the treeview
        self.refresh_vehicles()
    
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
        self.parking_system.stop_system()
        self.root.destroy()
    
    def run(self):
        """Start the real-time parking system"""
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.log_message("🚀 Real-Time Parking System Started!")
        self.log_message("💡 Use the 'Add Vehicle' tab to add your vehicles")
        self.log_message("📊 Monitor your vehicles in the 'My Vehicles' tab")
        self.root.mainloop()


def main():
    """Main function to run the real-time parking system"""
    print("🚗 Starting Real-Time Interactive Parking System...")
    print("=" * 70)
    print("Enhanced Features:")
    print("• Real-time vehicle addition and tracking")
    print("• Live notifications and alerts")
    print("• Interactive slot management")
    print("• Performance monitoring")
    print("• Tabbed interface for better organization")
    print("=" * 70)
    
    try:
        system = RealTimeParkingSystem()
        system.run()
    except Exception as e:
        print(f"Error starting system: {e}")


if __name__ == "__main__":
    main()
