# Warehouse Robot Simulation

A ROS 2 and Gazebo-based simulation of a differential-drive mobile robot in a warehouse environment.

This project focuses on establishing the robot model, simulation environment, and communication between ROS 2 and Gazebo. It serves as the foundation for future autonomous mobile robotics development.

## Current Features

- Differential-drive robot model described using URDF.
- Custom warehouse simulation environment using Gazebo SDF.
- Robot spawning into Gazebo.
- Velocity control through ROS 2 `/cmd_vel`.
- LiDAR sensor publishing LaserScan data on `/scan`.
- Odometry publishing on `/odom`.
- Robot joint states and TF broadcasting.
- Sensor and TF visualisation in RViz2.

## Technology Stack

| Component | Technology |
|---|---|
| Robotics middleware | ROS 2 Lyrical Luth |
| Simulation | Gazebo Jetty 10.7.0 |
| Robot description | URDF |
| Environment description | SDF |
| Visualisation | RViz2 |
| Gazebo–ROS communication | ros_gz_bridge |
| Programming language | Python |

## Project Structure

```text
warehouse_ws/
├── src/
│   ├── warehouse_bot_basics/
│   ├── warehouse_bot_description/
│   └── warehouse_bot_gazebo/
│ 
├── worlds/
│   └── warehouse_world.sdf
│
├── .gitignore
└── README.md
```

## Setup

Source your ROS 2 installation:

```bash
source /opt/ros/lyrical/setup.bash
```

Build the workspace:

```bash
cd ~/warehouse_ws
colcon build --symlink-install
source install/setup.bash
```

## Running the Simulation

Start Gazebo:

```bash
cd ~/warehouse_ws
gz sim -r worlds/warehouse_world.sdf
```

In a separate terminal, spawn the robot:

```bash
cd ~/warehouse_ws
source install/setup.bash
ros2 launch warehouse_bot_gazebo spawn.launch.py
```

## ROS 2 Topics

| Topic | Message Type | Purpose |
|---|---|---|
| `/cmd_vel` | `geometry_msgs/msg/Twist` | Velocity commands |
| `/scan` | `sensor_msgs/msg/LaserScan` | LiDAR measurements |
| `/odom` | `nav_msgs/msg/Odometry` | Robot odometry |
| `/world/empty/model/warehouse_bot/joint_state` | `sensor_msgs/msg/JointState` | Robot joint states |

Gazebo topics are bridged to ROS 2 using `ros_gz_bridge`.

## Current Development Status

The initial simulation and ROS 2–Gazebo communication milestone is complete. The robot can be spawned, controlled through velocity commands, and visualised with LiDAR and TF data.

Further development will build on this foundation.
