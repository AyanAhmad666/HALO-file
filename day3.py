
import csv
import math
import time

from datetime import datetime, timezone

from pymavlink import mavutil
import matplotlib.pyplot as plt


# ---------------------------------
# CONFIGURATION
# ---------------------------------

CONNECTION = "udp:127.0.0.1:14550"

DURATION = 60
LOG_INTERVAL = 1.0

CSV_FILE = "telemetry.csv"


# ---------------------------------
# CONNECT TO ARDUPILOT SITL
# ---------------------------------

def connect_vehicle():

    print("Connecting to ArduPilot SITL...")

    vehicle = mavutil.mavlink_connection(CONNECTION)

    heartbeat = vehicle.wait_heartbeat(timeout=10)

    if heartbeat is None:
        raise TimeoutError("No heartbeat received.")

    print("\nConnection established!")

    print("System ID:", vehicle.target_system)
    print("Component ID:", vehicle.target_component)

    return vehicle


# ---------------------------------
# TELEMETRY LOGGING
# ---------------------------------

def telemetry_logger(vehicle):

    print("\nStarting telemetry recording...")
    print("Duration:", DURATION, "seconds")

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

        while time.monotonic() - start < DURATION:

            message = vehicle.recv_match(
                blocking=False
            )

            if message is not None:

                msg_type = message.get_type()

                # GLOBAL POSITION
                if msg_type == "GLOBAL_POSITION_INT":

                    data["latitude"] = message.lat / 1e7

                    data["longitude"] = message.lon / 1e7

                    data["relative_altitude"] = (
                        message.relative_alt / 1000
                    )

                    vx = message.vx / 100
                    vy = message.vy / 100

                    data["ground_speed"] = math.sqrt(
                        vx**2 + vy**2
                    )

                    if message.hdg != 65535:

                        data["heading"] = message.hdg / 100

                # ATTITUDE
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

                # BATTERY INFORMATION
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

                # HEARTBEAT
                elif msg_type == "HEARTBEAT":

                    data["armed"] = bool(
                        message.base_mode &
                        mavutil.mavlink.MAV_MODE_FLAG_SAFETY_ARMED
                    )

                    data["flight_mode"] = (
                        mavutil.mode_string_v10(message)
                    )

            # RECORD DATA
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
                    f"Sample {len(rows)} | "
                    f"Altitude: {data['relative_altitude']} m | "
                    f"Speed: {data['ground_speed']} m/s | "
                    f"Mode: {data['flight_mode']}"
                )

                last_record = elapsed

            time.sleep(0.05)

    print("\nTelemetry recording completed.")

    print("Total samples:", len(rows))

    print("CSV saved:", CSV_FILE)

    return rows


# ---------------------------------
# VISUALISE TELEMETRY
# ---------------------------------

def plot_telemetry(rows):

    if not rows:

        print("No telemetry data available.")

        return

    timestamps = [
        datetime.fromisoformat(row["timestamp"])
        for row in rows
    ]

    start_time = timestamps[0]

    times = [
        (t - start_time).total_seconds()
        for t in timestamps
    ]

    altitude = [
        row["relative_altitude"]
        for row in rows
    ]

    speed = [
        row["ground_speed"]
        for row in rows
    ]

    # ALTITUDE GRAPH

    plt.figure(figsize=(10, 5))

    plt.plot(times, altitude, label="Altitude")

    plt.xlabel("Time (seconds)")
    plt.ylabel("Relative Altitude (m)")

    plt.title("UAV Altitude vs Time")

    plt.grid(True)
    plt.legend()

    plt.tight_layout()

    plt.savefig("altitude_plot.png")

    plt.close()

    # GROUND SPEED GRAPH

    plt.figure(figsize=(10, 5))

    plt.plot(times, speed, label="Ground Speed")

    plt.xlabel("Time (seconds)")
    plt.ylabel("Ground Speed (m/s)")

    plt.title("UAV Ground Speed vs Time")

    plt.grid(True)
    plt.legend()

    plt.tight_layout()

    plt.savefig("speed_plot.png")

    plt.close()

    print("\nGraphs generated successfully!")

    print("altitude_plot.png")
    print("speed_plot.png")


# ---------------------------------
# MAIN PROGRAM
# ---------------------------------

def main():

    vehicle = None

    try:

        vehicle = connect_vehicle()

        rows = telemetry_logger(vehicle)

        plot_telemetry(rows)

        print("\nDay 3 practical completed!")

    except KeyboardInterrupt:

        print("\nProgram stopped by user.")

    except Exception as error:

        print("\nERROR:", error)

    finally:

        if vehicle is not None:

            vehicle.close()

            print("MAVLink connection closed.")


if __name__ == "__main__":

    main()
