#!/usr/bin/env python3
import rclpy
from random import randint
from rclpy.node import Node
from std_msgs.msg import String

class RobotStatusPublisher(Node):
    def __init__(self):
        super().__init__('robot_status_publisher')
        self.robot_status_pub = self.create_publisher(String, 'robot_status', 10)
        self.timer = self.create_timer(1.0, self.publish_robot_status)
        self.get_logger().info("RobotStatusPublisher node has been started.")

    def get_status(self):
        val = randint(1, 10)
        if val <= 7:
            return "NORMAL"
        elif val <= 9:
            return "WARNING"
        else:
            return "ERROR"

    def publish_robot_status(self):
        msg = String()
        msg.data = self.get_status()
        self.robot_status_pub.publish(msg)
        self.get_logger().info(f"Robot status: {msg.data}")

def main(args=None):
    rclpy.init(args=args)
    node = RobotStatusPublisher()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()