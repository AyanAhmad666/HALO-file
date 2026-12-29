DAY 1

Explain how MAVLink connects an autopilot and external software

MAVLink (Micro Air Vehicle Link) is a lightweight communication protocol used by UAVs to exchange data between the flight controller (autopilot) and external software.
It enables two-way communication:
- Autopilot → External software: Sends telemetry such as GPS position, altitude, battery status, attitude and flight mode.
- External software → Autopilot: Sends commands such as arm, disarm, change flight mode and mission instructions.

How communication works -
1. The flight controller collects information from onboard sensors such as GPS, accelerometer, gyroscope and barometer.
2. The autopilot processes sensor data to estimate the drone's position and orientation.
3. The autopilot packages this information into MAVLink messages.
4. These messages are transmitted through Serial, UDP or TCP.
5. External software receives and interprets the messages.
6. The ground control station displays the information to the operator.
7. The operator can send commands back to the autopilot through MAVLink.
8. The autopilot processes the commands and sends acknowledgements when applicable.


Identify Heartbeat, Position and Attitude Messages

The HEARTBEAT message indicates that a MAVLink system or component is active and communicating. It is periodically transmitted by the autopilot, typically once per second. It 
allows Mission Planner to identify the vehicle, determine its current state and detect loss of communication if heartbeats stop arriving.

GLOBAL_POSITION_INT message This message provides the estimated global position and velocity of the UAV. It is generally based on the autopilot's navigation and sensor-fusion estimates.

The ATTITUDE message provides the orientation of the UAV relative to its reference coordinate frame. It contains three important rotational angles: roll, pitch, yaw.




DAY 2


- Script establishes a connection without errors.
- Successfully receives a heartbeat.
- Displays vehicle system and component identification.

<img width="1461" height="701" alt="kkk" src="https://github.com/user-attachments/assets/c9e27665-f2ee-4fbe-b860-375da96641a6" />

The Python script has successfully connected to ArduPilot SITL using the pymavlink library. It received a heartbeat, identifying System ID 1 and Component ID 0. It continuously reads heartbeat messages and displays the vehicle's status. Currently, the simulated drone is disarmed and operating in STABILIZE mode.



DAY 3


Explain each logged telemetry parameter

Parameter	Explanation
1) Latitude          - Geographic position of the UAV north or south of the Equator.
2) Longitude         - Geographic position east or west of the Prime Meridian.
3) Relative altitude -	Vertical height measured relative to the home position.
4) Ground speed	    - Horizontal speed of the UAV relative to the ground, measured in m/s.
5) Heading	Direction - In which the UAV's nose is pointing, measured in degrees (0–360°).
6) Roll	            - Rotation around the longitudinal axis, causing the UAV to tilt left or right.
7) Pitch	            - Rotation around the lateral axis, causing the UAV's nose to move up or down.
8) Yaw	              - Rotation around the vertical axis, changing the UAV's direction.
9) Battery voltage	  - Electrical voltage supplied by the battery, indicating its current electrical state.
10) Armed state	      - Indicates whether the flight controller has enabled the motors for operation.
11) Flight mode	      - Current operating mode, such as Stabilize, AltHold, Loiter or Guided.
12) Timestamp	        - Records the exact time at which a telemetry sample was collected.



Produce a CSV containing at least five telemetry parameters.

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("telemetry.csv")
df["timestamp"] = pd.to_datetime(df["timestamp"])
time = (df["timestamp"] - df["timestamp"].iloc[0]).dt.total_seconds()

plt.plot(time, df["relative_altitude_m"])

plt.xlabel("Time (seconds)")
plt.ylabel("Relative Altitude (m)")
plt.title("UAV Altitude vs Time")
plt.grid(True)

plt.show()


- Record at least 60 seconds of simulated telemetry.


<img width="847" height="1025" alt="image" src="https://github.com/user-attachments/assets/369b4aae-abf3-40e1-9b91-100571880675" />

1. Latitude - Latitude represents the geographical position of the UAV in the north-south direction relative to the Equator. It is measured in decimal degrees. Positive values indicate positions north of the Equator, while negative values indicate positions south. GPS uses latitude to determine the UAV's geographical location accurately.

2. Longitude - Longitude represents the geographical position of the UAV in the east-west direction relative to the Prime Meridian. It is measured in decimal degrees. Positive values indicate positions east, while negative values indicate positions west. Combined with latitude, longitude helps determine the UAV's precise geographical position using GPS.

3. Relative Altitude - Relative altitude represents the vertical height of the UAV above its home position. It is measured in metres. This parameter helps determine whether the UAV is climbing, descending or maintaining a particular height. It is useful for altitude control, flight monitoring and analysing vertical movement during flight.

4. Ground Speed - Ground speed represents the horizontal velocity of the UAV relative to the Earth's surface. It is measured in metres per second (m/s). It helps monitor the UAV's movement, acceleration and deceleration. Unlike airspeed, ground speed is affected by wind conditions and indicates actual movement over the ground.

5. Heading - Heading represents the direction in which the UAV's nose is pointing relative to magnetic or true north, depending on the reference used. It is measured in degrees from 0° to 360°. It helps determine the UAV's orientation and is important for navigation, directional control and autonomous flight.

6. Roll - Roll represents the rotation of the UAV around its longitudinal axis, which runs from nose to tail. It determines whether the aircraft tilts left or right. Roll is measured in degrees and is essential for controlling lateral movement, maintaining balance and performing coordinated turns during flight.

7. Pitch - Pitch represents the rotation of the UAV around its lateral axis, which runs from one side to the other. It determines whether the nose moves upward or downward. Measured in degrees, pitch controls forward and backward movement and plays an important role in maintaining flight stability.

8. Yaw - Yaw represents the rotation of the UAV around its vertical axis. It determines the direction in which the UAV's nose points when turning left or right. Measured in degrees, yaw is important for directional control, navigation and maintaining the correct orientation during autonomous and manual flight.

9. Battery Voltage - Battery voltage represents the electrical potential supplied by the UAV's battery to its electronic systems. It is measured in volts (V). Monitoring voltage helps identify battery depletion and potential power problems. It is important for ensuring sufficient electrical power and preventing unexpected power loss during flight.

10. Armed State - Armed state indicates whether the UAV's flight controller has enabled the motors for operation. It is represented as a Boolean value: True means armed, while False means disarmed. Monitoring this parameter helps determine the aircraft's operational readiness and verify whether motor operation has been enabled.

11. Flight Mode - Flight mode represents the current operating mode selected on the UAV's flight controller. Examples include Stabilize, Altitude Hold, Loiter, Auto and Guided. Each mode determines how the aircraft responds to pilot inputs, sensor information and autonomous commands, affecting its behaviour, navigation and level of automation.

12. Timestamp - A timestamp records the exact date and time when a telemetry sample is collected. It helps arrange flight information chronologically and correlate changes between different parameters. Timestamps are essential for analysing flight behaviour, generating graphs, identifying abnormalities and reconstructing the sequence of events during a simulated flight.




DAY 4


<img width="476" height="627" alt="image" src="https://github.com/user-attachments/assets/27b77f54-c5da-417e-ab9f-4d23e643ef1d" />
.
<img width="425" height="907" alt="image" src="https://github.com/user-attachments/assets/bf4f6134-3118-47ae-8935-ac5a20c666f6" />
.
<img width="346" height="86" alt="image" src="https://github.com/user-attachments/assets/1f226bdc-c1d4-4e38-a20c-56116e508966" />


This Python script successfully controls an ArduCopter simulated drone using pymavlink. First, it connects to SITL and verifies the vehicle's initial state. It requests autopilot information and switches the drone from LAND to GUIDED mode. Next, it sends an ARM command and confirms acceptance through COMMAND_ACK. The drone then takes off to 5 metres while Python continuously monitors altitude. After reaching the target, the script switches to LAND mode, monitors descent and verifies automatic disarming. Finally, it reports the vehicle's state as disarmed in LAND mode.


import argparse
import csv
import math
import os
import sys
import time
from datetime import datetime, timezone

from pymavlink import mavutil
import matplotlib.pyplot as plt


 ============================================================
# CONFIGURATION
# ============================================================

CONNECTION = "udp:127.0.0.1:14550"

HEARTBEAT_TIMEOUT = 10
COMMAND_TIMEOUT = 5
MAX_RETRIES = 3

LOG_DURATION = 60
LOG_INTERVAL = 1.0

TAKEOFF_ALTITUDE = 10.0
WAYPOINT_DISTANCE = 10.0
WAYPOINT_ALTITUDE = 10.0

CSV_FILE = "telemetry.csv"
PLOT_FILE = "telemetry_plot.png"


# ============================================================
# MAVLINK CONNECTION
# ============================================================

def connect_vehicle():

    print("\nConnecting to ArduPilot SITL...")

    vehicle = mavutil.mavlink_connection(CONNECTION)

    heartbeat = vehicle.wait_heartbeat(
        timeout=HEARTBEAT_TIMEOUT
    )

    if heartbeat is None:
        raise TimeoutError("No heartbeat received.")

    print("Connection established.")

    print("System ID:", vehicle.target_system)
    print("Component ID:", vehicle.target_component)

    print(
        "Autopilot:",
        mavutil.mavlink.enums["MAV_AUTOPILOT"][
            heartbeat.autopilot
        ].name
    )

    print(
        "Vehicle type:",
        mavutil.mavlink.enums["MAV_TYPE"][
            heartbeat.type
        ].name
    )

    return vehicle


# ============================================================
# VEHICLE STATUS
# ============================================================

def get_armed_state(vehicle):

    heartbeat = vehicle.recv_match(
        type="HEARTBEAT",
        blocking=True,
        timeout=2
    )

    if heartbeat is None:
        return None

    return bool(
        heartbeat.base_mode &
        mavutil.mavlink.MAV_MODE_FLAG_SAFETY_ARMED
    )


def get_flight_mode(vehicle):

    heartbeat = vehicle.recv_match(
        type="HEARTBEAT",
        blocking=True,
        timeout=2
    )

    if heartbeat is None:
        return "UNKNOWN"

    return mavutil.mode_string_v10(heartbeat)


def print_vehicle_status(vehicle):

    print("\n--- VEHICLE STATUS ---")

    print("Armed:", get_armed_state(vehicle))
    print("Flight mode:", get_flight_mode(vehicle))


# ============================================================
# COMMAND ACKNOWLEDGEMENT
# ============================================================

def send_command(
    vehicle,
    command,
    params=None,
    retries=MAX_RETRIES
):

    if params is None:
        params = [0] * 7

    for attempt in range(1, retries + 1):

        print(
            f"\nSending command {command}, "
            f"attempt {attempt}/{retries}"
        )

        vehicle.mav.command_long_send(
            vehicle.target_system,
            vehicle.target_component,
            command,
            0,
            *params
        )

        deadline = time.monotonic() + COMMAND_TIMEOUT

        while time.monotonic() < deadline:

            remaining = deadline - time.monotonic()

            ack = vehicle.recv_match(
                type="COMMAND_ACK",
                blocking=True,
                timeout=max(0.1, remaining)
            )

            if ack is None:
                break

            if ack.command != command:
                continue

            result = ack.result

            if result == mavutil.mavlink.MAV_RESULT_ACCEPTED:
                print("Command accepted.")
                return True

            if result == mavutil.mavlink.MAV_RESULT_IN_PROGRESS:
                print("Command still in progress.")
                continue

            print("Command rejected:", result)
            return False

        print("No matching acknowledgement received.")

    print("Maximum retries reached.")
    return False


# ============================================================
# FLIGHT MODE
# ============================================================

def set_flight_mode(vehicle, mode):

    mapping = vehicle.mode_mapping()

    if mode not in mapping:
        raise ValueError(f"Unsupported mode: {mode}")

    custom_mode = mapping[mode]

    print(f"\nRequesting {mode} mode...")

    vehicle.mav.set_mode_send(
        vehicle.target_system,
        mavutil.mavlink.MAV_MODE_FLAG_CUSTOM_MODE_ENABLED,
        custom_mode
    )

    deadline = time.monotonic() + COMMAND_TIMEOUT

    while time.monotonic() < deadline:

        heartbeat = vehicle.recv_match(
            type="HEARTBEAT",
            blocking=True,
            timeout=1
        )

        if heartbeat is None:
            continue

        current_mode = mavutil.mode_string_v10(heartbeat)

        if current_mode == mode:
            print("Flight mode changed successfully.")
            return True

    raise TimeoutError(
        f"Vehicle did not confirm {mode} mode."
    )


# ============================================================
# ARM AND DISARM
# ============================================================

def arm_vehicle(vehicle):

    print("\nArming vehicle...")

    success = send_command(
        vehicle,
        mavutil.mavlink.MAV_CMD_COMPONENT_ARM_DISARM,
        [1, 0, 0, 0, 0, 0, 0],
        retries=MAX_RETRIES
    )

    if not success:
        raise RuntimeError("Arming command failed.")

    deadline = time.monotonic() + COMMAND_TIMEOUT

    while time.monotonic() < deadline:

        if get_armed_state(vehicle) is True:
            print("Vehicle armed.")
            return

    raise TimeoutError("Armed state not confirmed.")


def disarm_vehicle(vehicle):

    print("\nDisarming vehicle...")

    success = send_command(
        vehicle,
        mavutil.mavlink.MAV_CMD_COMPONENT_ARM_DISARM,
        [0, 0, 0, 0, 0, 0, 0],
        retries=1
    )

    if not success:
        raise RuntimeError("Disarming command failed.")


# ============================================================
# TAKEOFF
# ============================================================

def takeoff(vehicle, altitude):

    print(f"\nRequesting takeoff to {altitude} metres...")

    # Takeoff commands are deliberately not retried automatically.
    # A missing ACK does not prove that the first command failed.

    success = send_command(
        vehicle,
        mavutil.mavlink.MAV_CMD_NAV_TAKEOFF,
        [0, 0, 0, 0, 0, 0, altitude],
        retries=1
    )

    if not success:
        raise RuntimeError(
            "Takeoff was not acknowledged. "
            "Check vehicle state before proceeding."
        )

    print("Takeoff command accepted.")


# ============================================================
# POSITION INFORMATION
# ============================================================

def get_global_position(vehicle):

    message = vehicle.recv_match(
        type="GLOBAL_POSITION_INT",
        blocking=True,
        timeout=5
    )

    if message is None:
        raise TimeoutError("Position information unavailable.")

    latitude = message.lat / 1e7
    longitude = message.lon / 1e7
    relative_altitude = message.relative_alt / 1000

    return latitude, longitude, relative_altitude


# ============================================================
# WAYPOINT NAVIGATION
# ============================================================

def calculate_waypoint(lat, lon, distance):

    # Approximate local displacement towards north-east.

    latitude_offset = distance / 111111

    longitude_offset = (
        distance /
        (111111 * max(0.01, abs(math.cos(math.radians(lat)))))
    )

    return (
        lat + latitude_offset,
        lon + longitude_offset
    )


def navigate_to_waypoint(vehicle):

    print("\nReading current position...")

    lat, lon, altitude = get_global_position(vehicle)

    target_lat, target_lon = calculate_waypoint(
        lat,
        lon,
        WAYPOINT_DISTANCE
    )

    print("Current position:", lat, lon)
    print("Target position:", target_lat, target_lon)

    # Position fields active.
    # Velocity, acceleration, yaw and yaw rate ignored.

    type_mask = 0x0DF8

    vehicle.mav.set_position_target_global_int_send(
        0,
        vehicle.target_system,
        vehicle.target_component,
        mavutil.mavlink.MAV_FRAME_GLOBAL_RELATIVE_ALT_INT,
        type_mask,
        int(target_lat * 1e7),
        int(target_lon * 1e7),
        WAYPOINT_ALTITUDE,
        0, 0, 0,
        0, 0, 0,
        0, 0
    )

    print("Waypoint target transmitted.")

    print(
        "Note: Position-target messages do not use "
        "COMMAND_ACK. Monitor vehicle position to "
        "verify navigation."
    )


# ============================================================
# TELEMETRY MONITORING AND LOGGING
# ============================================================

def telemetry_logger(vehicle, duration=LOG_DURATION):

    print("\nStarting telemetry logger...")
    print(f"Recording for {duration} seconds.")

    fields = [
        "timestamp",
        "latitude",
        "longitude",
        "relative_altitude",
        "ground_speed",
        "heading",
        "roll",
        "pitch",
        "yaw",
        "battery_voltage",
        "armed",
        "flight_mode"
    ]

    data = {
        "latitude": None,
        "longitude": None,
        "relative_altitude": None,
        "ground_speed": None,
        "heading": None,
        "roll": None,
        "pitch": None,
        "yaw": None,
        "battery_voltage": None,
        "armed": None,
        "flight_mode": "UNKNOWN"
    }

    rows = []

    start = time.monotonic()
    last_record = 0

    with open(CSV_FILE, "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fields
        )

        writer.writeheader()

        while time.monotonic() - start < duration:

            message = vehicle.recv_match(
                blocking=False
            )

            if message is not None:

                msg_type = message.get_type()

                if msg_type == "GLOBAL_POSITION_INT":

                    data["latitude"] = message.lat / 1e7
                    data["longitude"] = message.lon / 1e7

                    data["relative_altitude"] = (
                        message.relative_alt / 1000
                    )

                    vx = message.vx / 100
                    vy = message.vy / 100

                    data["ground_speed"] = math.sqrt(
                        vx ** 2 + vy ** 2
                    )

                    if message.hdg != 65535:
                        data["heading"] = message.hdg / 100

                elif msg_type == "ATTITUDE":

                    data["roll"] = math.degrees(
                        message.roll
                    )

                    data["pitch"] = math.degrees(
                        message.pitch
                    )

                    data["yaw"] = math.degrees(
                        message.yaw
                    )

                elif msg_type == "SYS_STATUS":

                    if message.voltage_battery != 65535:

                        data["battery_voltage"] = (
                            message.voltage_battery / 1000
                        )

                elif msg_type == "BATTERY_STATUS":

                    if message.voltages:

                        valid_voltages = [
                            v for v in message.voltages
                            if v != 0 and v != 65535
                        ]

                        if valid_voltages:

                            data["battery_voltage"] = (
                                sum(valid_voltages) / 1000
                            )

                elif msg_type == "HEARTBEAT":

                    data["armed"] = bool(
                        message.base_mode &
                        mavutil.mavlink.MAV_MODE_FLAG_SAFETY_ARMED
                    )

                    data["flight_mode"] = (
                        mavutil.mode_string_v10(message)
                    )

            elapsed = time.monotonic() - start

            if elapsed - last_record >= LOG_INTERVAL:

                row = {
                    "timestamp": datetime.now(
                        timezone.utc
                    ).isoformat(),

                    **data
                }

                writer.writerow(row)
                file.flush()

                rows.append(row)

                print(
                    f"Recorded {len(rows)} | "
                    f"Altitude: {data['relative_altitude']} m | "
                    f"Speed: {data['ground_speed']} m/s | "
                    f"Mode: {data['flight_mode']}"
                )

                last_record = elapsed

            time.sleep(0.05)

    print("\nTelemetry logging completed.")
    print("Records:", len(rows))
    print("Saved:", CSV_FILE)

    return rows


# ============================================================
# MATPLOTLIB VISUALISATION
# ============================================================

def plot_telemetry(rows):

    if not rows:
        print("No telemetry data available for plotting.")
        return

    times = list(range(len(rows)))

    altitude = [
        row["relative_altitude"] for row in rows
    ]

    speed = [
        row["ground_speed"] for row in rows
    ]

    plt.figure(figsize=(10, 5))

    plt.plot(times, altitude, label="Altitude (m)")

    plt.xlabel("Time (seconds)")
    plt.ylabel("Altitude (m)")
    plt.title("UAV Altitude vs Time")
    plt.grid(True)
    plt.legend()

    plt.tight_layout()
    plt.savefig("altitude_plot.png")
    plt.close()

    plt.figure(figsize=(10, 5))

    plt.plot(times, speed, label="Ground Speed (m/s)")

    plt.xlabel("Time (seconds)")
    plt.ylabel("Ground Speed (m/s)")
    plt.title("UAV Ground Speed vs Time")
    plt.grid(True)
    plt.legend()

    plt.tight_layout()
    plt.savefig("speed_plot.png")
    plt.close()

    print("Graphs saved:")
    print("altitude_plot.png")
    print("speed_plot.png")


# ============================================================
# GUIDED CONTROL WORKFLOW
# ============================================================

def guided_control(vehicle):

    print("\n--- GUIDED CONTROL WORKFLOW ---")

    if get_armed_state(vehicle) is True:
        raise RuntimeError(
            "Vehicle is already armed. "
            "Check its state before starting."
        )

    set_flight_mode(vehicle, "GUIDED")

    arm_vehicle(vehicle)

    takeoff(vehicle, TAKEOFF_ALTITUDE)

    print("\nMonitoring takeoff altitude...")

    deadline = time.monotonic() + 60

    while time.monotonic() < deadline:

        lat, lon, altitude = get_global_position(vehicle)

        print(
            f"Relative altitude: {altitude:.2f} m"
        )

        if altitude >= TAKEOFF_ALTITUDE * 0.9:
            print("Takeoff altitude reached.")
            break

    else:
        raise TimeoutError("Takeoff altitude not reached.")

    navigate_to_waypoint(vehicle)

    print("\nWaypoint target sent.")

    print(
        "Monitoring waypoint navigation is required "
        "before declaring arrival."
    )

    # No automatic second waypoint or disarm is performed.
    # The operator can inspect telemetry and request RTL.

def main():

    parser = argparse.ArgumentParser(
        description="ArduPilot SITL MAVLink application"
    )

    parser.add_argument(
        "--control",
        action="store_true",
        help="Enable Guided-mode SITL control sequence"
    )

    parser.add_argument(
        "--duration",
        type=int,
        default=LOG_DURATION,
        help="Telemetry logging duration in seconds"
    )

    args = parser.parse_args()

    vehicle = None

    try:

        vehicle = connect_vehicle()

        print_vehicle_status(vehicle)

        if args.control:

            print("\nCONTROL MODE ENABLED.")

            confirmation = input(
                "Confirm that this is a SITL instance "
                "and not a real aircraft. Type SITL: "
            )

            if confirmation != "SITL":
                print("Control sequence cancelled.")
                return

            guided_control(vehicle)

        rows = telemetry_logger(
            vehicle,
            duration=args.duration
        )

        plot_telemetry(rows)

        print("\n--- FINAL VEHICLE STATUS ---")

        print_vehicle_status(vehicle)

        print("\nApplication completed.")

    except KeyboardInterrupt:

        print("\nApplication interrupted by user.")

    except Exception as error:

        print("\nERROR:", error)

    finally:

        if vehicle is not None:

            print("\nClosing MAVLink connection.")

            vehicle.close()


if __name__ == "__main__":
    main()


DAY 5




