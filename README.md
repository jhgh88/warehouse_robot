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

---

## Progress Update

* **Current Branch:** `feat/week2-warehouse-slam` (branched from `fix/auto-ros-gz-bridge`, commit `5d342b9`)

### Completed — Week 1 Infrastructure Fixes
* Added `ros_gz_bridge` (`parameter_bridge`) to `src/warehouse_bot_gazebo/launch/spawn.launch.py` to auto-bridge `/clock`, `/cmd_vel`, `/odom`, `/tf`, `/world/empty/model/warehouse_bot/joint_state`, and `/scan` (remapped from Gazebo's full topic paths).
* Enabled `use_sim_time: True` on `robot_state_publisher` so TF timestamps sync with Gazebo's `/clock`.
* Standardized TF frame IDs in `src/warehouse_bot_description/urdf/warehouse_bot.urdf` (`<frame_id>odom</frame_id>` and `<child_frame_id>base_footprint</child_frame_id>`), merging the split TF tree into one chain: `odom -> base_footprint -> base_link -> lidar_link / left_wheel_link / right_wheel_link / caster_wheel_link`.
* Verified `/cmd_vel` driving, `/odom` publishing (`frame_id: odom`, `child_frame_id: base_footprint`), and 360° `/scan` readings (`0.3 m`–`10.0 m` range). *(Note: IMU is not implemented; 2D SLAM uses LiDAR, odometry, and TF.)*

### In Progress — Week 2 (Warehouse Layout & SLAM Prep)
* Created a 12 m × 10 m warehouse layout in `worlds/warehouse_preview.sdf` (4 perimeter walls, 4 shelf rows with 1.2 m corridors, 2.8 m open central aisle, original `lidar_test_box`, plus `obstacle_crate` and `obstacle_pallet`, all taller than the 0.325 m LiDAR beam height).
* Kept `<world name="empty">` inside the SDF so existing `ros_gz_bridge` and `robot_state_publisher` topic paths remain valid.
* **Pending:** Promote `worlds/warehouse_preview.sdf` to `worlds/warehouse_world.sdf` as the standard map and re-verify `/scan` hits walls and shelves with Gazebo and `spawn.launch.py` running together.

### Next Steps
* Finalize `worlds/warehouse_world.sdf` and confirm live `/scan` wall distances across the enclosed room.
* Install and configure `slam_toolbox`.
* Drive the robot with `teleop_twist_keyboard` to build and save the 2D occupancy grid map (`.pgm` and `.yaml`).
* Merge `fix/auto-ros-gz-bridge` and `feat/week2-warehouse-slam` into `main` via Pull Request.
