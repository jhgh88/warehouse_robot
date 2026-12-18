#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class RobotStatusSubscriber(Node):

    def __init__(self):
        super().__init__('robot_status_subscriber')
        self.robot_status_sub = self.create_subscription(String, 'robot_status', self.robot_status_callback, 10)

    def robot_status_callback(self, msg: String):
        self.get_logger().info(f"Received robot status: {msg.data}")

def main(args=None):
    rclpy.init(args=args)
    node = RobotStatusSubscriber()
    rclpy.spin(node)
    rclpy.shutdown()
