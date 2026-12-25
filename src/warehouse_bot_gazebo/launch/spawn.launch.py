from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():

    # 1. Get the path to the URDF file
    pkg_description = get_package_share_directory('warehouse_bot_description')
    urdf_path = os.path.join(pkg_description, 'urdf', 'warehouse_bot.urdf')

    # 2. Open and read URDF file
    with open(urdf_path, 'r') as file:
        robot_desc_string = file.read()

    # 3. Define the robot_state_publisher node
    rsp_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{'robot_description': robot_desc_string,'use_sim_time': True,}],
        remappings=[
            ('/joint_states', '/world/empty/model/warehouse_bot/joint_state')
        ]
    )

    # 4. Define the node that spawns the robot in gazebo
    spawn_node = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=[
            '-topic', '/robot_description',
            '-name', 'warehouse_bot'
        ],
        output='screen',
    )

    # 5. Bridge Gazebo topics to/from ROS 2 automatically
    bridge_node = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=[
            '/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock',
            '/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist',
            '/model/warehouse_bot/odometry@nav_msgs/msg/Odometry[gz.msgs.Odometry',
            '/model/warehouse_bot/tf@tf2_msgs/msg/TFMessage[gz.msgs.Pose_V',
            '/world/empty/model/warehouse_bot/joint_state@sensor_msgs/msg/JointState[gz.msgs.Model',
            '/world/empty/model/warehouse_bot/link/base_footprint/sensor/lidar_sensor/scan@sensor_msgs/msg/LaserScan[gz.msgs.LaserScan',
        ],
        remappings=[
            ('/model/warehouse_bot/odometry', '/odom'),
            ('/model/warehouse_bot/tf', '/tf'),
            ('/world/empty/model/warehouse_bot/link/base_footprint/sensor/lidar_sensor/scan', '/scan'),
        ],
        output='screen',
    )

    # 5. Add both nodes to the LaunchDescription and return it
    return LaunchDescription([
        rsp_node,
        spawn_node,
	bridge_node
    ])
