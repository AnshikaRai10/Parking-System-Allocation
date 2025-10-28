# 🚗 User Guide - Real-Time Interactive Parking System

## 🎯 Quick Start

### Launch the System
```bash
# Option 1: Use the quick launcher (Recommended)
python launch.py

# Option 2: Direct launch
python main.py realtime

# Option 3: Basic interactive mode
python main.py interactive
```

## 🚀 Real-Time Interactive Mode (Recommended)

### Features
- **Tabbed Interface**: Organized into 4 main tabs
- **Real-Time Updates**: Live system monitoring every second
- **Vehicle Tracking**: Track your vehicles from addition to departure
- **Live Notifications**: Instant feedback on all actions
- **Interactive Controls**: Easy vehicle management

### Tab Overview

#### 1. 🚗 Add Vehicle Tab
**Purpose**: Add your vehicles to the parking system

**How to Use**:
1. **Select Vehicle Type**:
   - `NORMAL`: Regular cars, SUVs
   - `EMERGENCY`: Ambulances, fire trucks, police cars
   - `VIP`: Government officials, premium customers
   - `MOTORCYCLE`: Bikes and scooters

2. **Enter Vehicle ID**:
   - Type your own ID (e.g., "MY_CAR_001")
   - Or click "🎲 Auto ID" for automatic generation

3. **Add Vehicle**:
   - Click "🚗 Add My Vehicle"
   - Watch for instant notification
   - Check "My Vehicles" tab to track status

**Quick Actions**:
- 🚨 **Emergency Vehicle**: Instantly add emergency vehicle
- 👑 **VIP Vehicle**: Add VIP vehicle with priority
- 🏍️ **Motorcycle**: Add motorcycle to system

#### 2. 📊 Monitor Tab
**Purpose**: Real-time system monitoring and slot visualization

**Features**:
- **System Status**: Live statistics and performance metrics
- **Parking Slots**: Visual representation of all slots
  - 🟢 **Green**: Available slots
  - 🔴 **Red**: Occupied by other vehicles
  - 🟣 **Purple**: Your vehicles (highlighted)

**Information Displayed**:
- Total/occupied/available slots
- Vehicles served and emergency vehicles
- Average wait time
- Queue sizes (FCFS and Priority)
- System uptime
- Your vehicle count

#### 3. 👤 My Vehicles Tab
**Purpose**: Track and manage your vehicles

**Features**:
- **Vehicle List**: Table showing all your vehicles
- **Status Tracking**: Real-time status updates
- **Duration Tracking**: How long each vehicle has been in system
- **Slot Information**: Which slot your vehicle is parked in

**Columns**:
- **ID**: Your vehicle identifier
- **Type**: Vehicle type (NORMAL, EMERGENCY, etc.)
- **Status**: Current status (In Queue, Parked, etc.)
- **Slot**: Assigned slot number
- **Added Time**: When you added the vehicle
- **Duration**: How long in the system

**Actions**:
- 🚪 **Remove Selected Vehicle**: Remove vehicle from system
- 🔄 **Refresh**: Update the display

#### 4. 📝 Log Tab
**Purpose**: System event logging and history

**Features**:
- **Real-Time Logging**: All system events
- **Timestamped Entries**: Precise timing of events
- **Event Types**: Vehicle additions, slot assignments, departures
- **Auto-Scrolling**: Always shows latest events

**Actions**:
- 🗑️ **Clear Log**: Clear the log history

## 🎮 Basic Interactive Mode

### Features
- **Simplified Interface**: Single-window design
- **Quick Vehicle Addition**: Streamlined process
- **Real-Time Monitoring**: Live system updates
- **User Vehicle Tracking**: Track your vehicles

### How to Use
1. **Add Vehicle**:
   - Select vehicle type from dropdown
   - Enter or auto-generate vehicle ID
   - Click "🚗 Add My Vehicle"

2. **Monitor System**:
   - Watch real-time slot status
   - View system statistics
   - Track your vehicles

3. **Quick Actions**:
   - Use emergency, VIP, or motorcycle buttons
   - Monitor queue status
   - View system log

## 📊 Understanding the System

### Vehicle Priorities
1. **🚨 Emergency** (Priority 1): Immediate access
2. **👑 VIP** (Priority 2): High priority access
3. **🚗 Normal** (Priority 3): Standard FCFS processing
4. **🏍️ Motorcycle** (Priority 4): Lower priority

### Scheduling Algorithms
- **FCFS (First Come First Serve)**: For normal vehicles
- **Priority Scheduling**: For emergency and VIP vehicles
- **Hybrid Approach**: Combines both for optimal performance

### Real-Time Features
- **Live Updates**: System updates every second
- **Instant Feedback**: Immediate notifications
- **Visual Indicators**: Color-coded slot status
- **Status Tracking**: Real-time vehicle status

## 🎯 Best Practices

### Adding Vehicles
1. **Use Descriptive IDs**: Make vehicle IDs easy to identify
2. **Choose Correct Type**: Select appropriate vehicle type
3. **Monitor Status**: Check "My Vehicles" tab regularly
4. **Use Quick Actions**: For common vehicle types

### Monitoring System
1. **Watch Slot Colors**: 
   - Green = Available
   - Red = Occupied by others
   - Purple = Your vehicles
2. **Check Statistics**: Monitor system performance
3. **Review Logs**: Check system events
4. **Track Queues**: Monitor waiting vehicles

### Managing Vehicles
1. **Regular Updates**: System updates automatically
2. **Remove When Done**: Clean up completed vehicles
3. **Monitor Duration**: Track how long vehicles are parked
4. **Check Status**: Ensure vehicles are processed correctly

## 🔧 Troubleshooting

### Common Issues

#### Vehicle Not Appearing
- **Check ID**: Ensure vehicle ID is unique
- **Verify Type**: Confirm vehicle type selection
- **Check Log**: Look for error messages
- **Refresh Display**: Use refresh button

#### System Not Updating
- **Wait a Moment**: Updates occur every second
- **Check Connection**: Ensure system is running
- **Restart System**: Close and reopen if needed

#### Vehicle Stuck in Queue
- **Check Priority**: Emergency/VIP get priority
- **Monitor Slots**: Wait for available slots
- **System Load**: High load may cause delays

### Performance Tips
1. **Close Unused Tabs**: Reduce system load
2. **Clear Logs**: Remove old log entries
3. **Monitor Resources**: Check system performance
4. **Regular Cleanup**: Remove completed vehicles

## 🚀 Advanced Features

### Real-Time Notifications
- **Instant Feedback**: Immediate action confirmation
- **Status Updates**: Real-time vehicle status changes
- **System Alerts**: Important system events
- **Auto-Clear**: Notifications clear automatically

### Visual Indicators
- **Color Coding**: Easy status identification
- **Real-Time Updates**: Live visual changes
- **Scrollable Views**: Handle large numbers of slots
- **Responsive Design**: Adapts to different screen sizes

### Data Persistence
- **SQLite Database**: All data saved automatically
- **Historical Records**: Complete vehicle history
- **Performance Metrics**: Long-term statistics
- **System Logs**: Detailed event logging

## 📱 System Requirements

### Minimum Requirements
- **Python 3.8+**: Required for all features
- **tkinter**: Built-in GUI library
- **4GB RAM**: For smooth operation
- **100MB Storage**: For database and logs

### Recommended
- **Python 3.9+**: Latest features
- **8GB RAM**: Better performance
- **SSD Storage**: Faster database operations
- **Dual Monitor**: Better multitasking

## 🎓 Learning Mode

### Educational Features
- **Algorithm Visualization**: See scheduling in action
- **Real-Time Statistics**: Understand system performance
- **Interactive Learning**: Hands-on experience
- **Documentation**: Comprehensive guides

### Practice Scenarios
1. **Normal Operation**: Add regular vehicles
2. **Emergency Response**: Test emergency vehicle priority
3. **High Load**: Simulate busy periods
4. **Mixed Traffic**: Combine different vehicle types

## 📞 Support

### Getting Help
1. **Check Documentation**: Read README.md and guides
2. **Review Logs**: Check system log for errors
3. **Test Mode**: Use performance tests to verify system
4. **Demo Mode**: Run demo_script.py for examples

### Common Commands
```bash
# Launch real-time system
python main.py realtime

# Run interactive demo
python demo_script.py

# Check system help
python main.py help

# Run performance tests
python main.py test
```

---

*This user guide provides comprehensive instructions for using the Real-Time Interactive Parking System. For technical details, see the algorithm_analysis.md and README.md files.*
