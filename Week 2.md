Day 1


Explain the role of an autopilot.

Autopilot is an electronic software system that automatically controls an aircraft's flight by maintaining its desired attitude, altitude, speed, heading, and position without needing human intervention or at times a bit of it. It continuously receives information from onboard sensors, processes that information, determines the necessary corrections, and sends commands to motors or control surfaces.

Identify major components of a flight-control system.

Sensor inputs: Sensors collect information about the aircraft's movement, orientation, altitude and position. Eg: IMU, Braometer, etc
Flight Controller – Processing Section: It is the central processing unit of the UAV. It receives sensor data, estimates the aircraft's state and calculates the necessary control commands.
Actuators – Output: Actuators convert electrical control signals into physical movement or force.

<img width="939" height="1253" alt="image" src="https://github.com/user-attachments/assets/8d436f41-a1b6-4159-b166-3000b53384b6" />


Day 2

Identify the function of the five sensor types:

1)	IMU (Inertial Measurement Unit)
•	Contains accelerometers and gyroscopes.
•	Accelerometers measure linear acceleration along three axes (X, Y, Z).
•	Gyroscopes measure angular velocity (roll, pitch, yaw rates).
•	Helps determine aircraft orientation and motion.
•	Essential for flight stabilization.

2)	Barometer (Pressure Sensor)
•	Measures atmospheric pressure.
•	Estimates aircraft altitude based on pressure changes.
•	Helps maintain a constant altitude.
•	Commonly used in Altitude Hold mode.

3) GPS / GNSS Sensor
•	Determines geographical position (latitude and longitude).
•	Provides ground speed and direction of movement.
•	Helps with navigation and waypoint following.
•	Enables position-hold and return-to-home functions.

4)	Magnetometer (Compass)
•	Measures the Earth's magnetic field.
•	Helps determine the aircraft's heading (direction it faces).
•	Provides heading reference for navigation.
•	Helps prevent heading drift when combined with other sensors.

5)	Airspeed Sensor (Pitot Tube)
•	Measures dynamic air pressure using a Pitot-static system.
•	Estimates the aircraft's airspeed relative to surrounding air.
•	Helps prevent stalls and excessive airspeed.
•	Important for fixed-wing aircraft flight control.


2. Why Is a Single Sensor Insufficient for Complete Aircraft State Estimation?

A single sensor cannot measure every parameter required to understand an aircraft's complete flight condition. Each sensor has limitations and measures only specific physical quantities. To overcome individual sensor limitations, flight controllers use a technique called Sensor Fusion.
Sensor fusion combines information from multiple sensors to produce a more accurate and reliable estimate of the aircraft's state.

<img width="939" height="1253" alt="image" src="https://github.com/user-attachments/assets/bb767745-05cf-4fde-a16d-8754ceaddc36" />


An aircraft requires multiple sensors because no individual sensor can measure all flight parameters accurately. By combining measurements through sensor fusion algorithms such as EKF, the flight controller obtains a reliable estimate of the aircraft's position, velocity, altitude, attitude and heading. This information allows the autopilot to maintain stable and controlled flight.


Day 3


Explain each PID term
PID stands for Proportional, Integral, and Derivative. A PID controller is a mathematical control algorithm that continuously adjusts an output to reduce the difference between the desired value (setpoint) and the actual measured value (feedback).
•	Proportional (P) – Reacts to the present error.
P determines how strongly the controller reacts to the current error.
•	Integral (I) – Reacts to errors integrated over time. Small error over a long time can produce a significant correction.
•	Derivative (D) – D reacts to how quickly the error is changing.

                   
•	Kp is proportional gain.
•	Ki is integral gain
•	Kd is derivative gain

Open-Loop vs Closed-Loop Control
Feature	Open-loop	Closed-loop
Feedback	No	Yes
Error correction	No	Yes
Complexity	Low	Higher
Accuracy	Generally lower	Generally higher
Disturbance handling	Poor	Better
UAV example	Fixed motor command without feedback	PID-based stabilization

MAVLink

MAVLink (Micro Air Vehicle Link) is a communication protocol used in drones and UAVs to exchange information between the flight controller, ground control station, companion computers and other onboard systems. For example, when a drone is flying, the flight controller needs to send information such as altitude, GPS position, battery voltage and speed to the ground control station. MAVLink helps transfer this information.

PID

PID stands for Proportional, Integral and Derivative. It is a feedback-based control algorithm used in UAVs to maintain stability, control movement and minimize errors between the desired aircraft state and its actual state.

Three Components of PID Control
Proportional (P) – Present Error - The proportional term produces a correction based on the current error. A larger error results in a larger correction, while a smaller error produces a smaller correction.
Integral (I) – Accumulated Past Error - The integral term considers the accumulated error over time. It helps eliminate persistent errors that the proportional controller may not completely correct.
Derivative (D) – Rate of Change of Error - The derivative term responds to how quickly the error changes. It provides damping and helps prevent excessive corrections, overshooting and oscillations.

The PID controller is represented by:
u(t) = Kp × e(t) + Ki × ∫e(t)dt + Kd × de(t)/dt
Where:
•	u(t) = Controller output
•	e(t) = Error between desired and actual values
•	Kp = Proportional gain
•	Ki = Integral gain
•	Kd = Derivative gain
PID controllers are widely used in drone flight stabilization. The flight controller receives measurements from the IMU, compares the actual orientation with the desired orientation and calculates the required corrections.
These corrections are sent to the Electronic Speed Controllers (ESCs), which adjust motor speeds to maintain the desired aircraft attitude.



DAY 4

 <img width="940" height="528" alt="image" src="https://github.com/user-attachments/assets/b337834e-17c1-4ead-a4b4-576feb4bd7af" />

 <img width="940" height="524" alt="image" src="https://github.com/user-attachments/assets/1bb2417a-1eda-4421-9fc8-d5eb2c889dd9" />


DAY 5


https://github.com/user-attachments/assets/a7797822-689c-4c9d-b2a4-b374fe4c0c83

The mission involves executing an autonomous waypoint flight using ArduPilot SITL and Mission Planner. The vehicle is programmed to take off to 10 metres, navigate through four predefined waypoints, and return to its launch location using RTL.



DAY 6


https://github.com/user-attachments/assets/fc1d1175-8dd9-4c05-bd7c-12d791c99dfc


<img width="560" height="455" alt="image" src="https://github.com/user-attachments/assets/b795d360-c5e8-4cc6-9533-d702703accca" />

1. Altitude (m): Shows the aircraft’s current height in metres relative to its altitude reference. A negative value such as −0.06 m indicates it is slightly below the reference level(noise), usually due to sensor variation or ground-level estimation.

2. GroundSpeed (m/s): Displays the aircraft’s speed over the ground in metres per second. A reading of 0.00 m/s means the aircraft is stationary. During flight, it helps monitor movement and navigation progress.

3. Dist to WP (m): Shows the remaining distance between the aircraft’s current position and its active waypoint. A value of 0.00 m generally means the aircraft is at the waypoint or no waypoint is currently active.

4. Yaw (deg): Indicates the aircraft’s heading or rotation around its vertical axis, measured in degrees. A reading of 330.39° means the aircraft is pointing approximately northwest, using 0° as north.

5. Vertical Speed (m/s): Shows how quickly the aircraft is climbing or descending. Positive values indicate climbing, while negative values indicate descending. A reading of −0.01 m/s indicates almost no vertical movement.

6. DistToMAV: Displays the distance from the aircraft to the MAV (Micro Air Vehicle) reference position used by Mission Planner. A value of 0.00 m indicates no reported separation, commonly when the aircraft is at its reference position.
