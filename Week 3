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

"C:\Users\ayan_\Pictures\Screenshots\kkk.png"
