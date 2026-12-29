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



DAY 5




