
from pymavlink import mavutil
import time

# Establish MAVLink connection
CONNECTION = "udp:127.0.0.1:14550"

print("Connecting to ArduPilot SITL...")

vehicle = mavutil.mavlink_connection(CONNECTION)

# Wait for heartbeat
print("Waiting for heartbeat...")

heartbeat = vehicle.wait_heartbeat(timeout=10)

if heartbeat is None:
    print("Connection failed: No heartbeat received.")
    exit()

print("\nConnection established successfully!")

# Display vehicle identification
print("System ID:", vehicle.target_system)
print("Component ID:", vehicle.target_component)

# Identify autopilot
autopilot = mavutil.mavlink.enums["MAV_AUTOPILOT"][
    heartbeat.autopilot
].name

# Identify vehicle type
vehicle_type = mavutil.mavlink.enums["MAV_TYPE"][
    heartbeat.type
].name

print("Autopilot:", autopilot)
print("Vehicle Type:", vehicle_type)

print("\nMonitoring vehicle heartbeat...")

try:
    while True:

        heartbeat = vehicle.recv_match(
            type="HEARTBEAT",
            blocking=True,
            timeout=5
        )

        if heartbeat is None:
            print("Warning: Heartbeat timeout!")
            continue

        # Check armed state
        armed = bool(
            heartbeat.base_mode &
            mavutil.mavlink.MAV_MODE_FLAG_SAFETY_ARMED
        )

        # Get flight mode
        flight_mode = mavutil.mode_string_v10(heartbeat)

        print("\n--- VEHICLE STATUS ---")
        print("System ID:", vehicle.target_system)
        print("Component ID:", vehicle.target_component)
        print("Armed:", armed)
        print("Flight Mode:", flight_mode)
        print("Heartbeat: RECEIVED")

        time.sleep(1)

except KeyboardInterrupt:
    print("\nMonitoring stopped by user.")

finally:
    vehicle.close()
    print("MAVLink connection closed.")
