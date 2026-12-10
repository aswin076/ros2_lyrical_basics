#!/usr/bin/env python3
import rclpy
import random
from rclpy.node import Node
from geometry_msgs.msg import Twist


class SpeedPublisher(Node):
    def __init__(self):
        super().__init__('speed_publisher')
        self.publisher_ = self.create_publisher(Twist, 'cmd_vel', 10)
        self.timer = self.create_timer(1.0, self.timer_callback)

    def timer_callback(self):
        msg = Twist()
        msg.linear.x = round(random.uniform(0.0, 3.0), 2)
        msg.angular.z = round(random.uniform(-1.5, 1.5), 2)
        self.publisher_.publish(msg)
        self.get_logger().info(
            f'Speed -> linear: {msg.linear.x} m/s | angular: {msg.angular.z} rad/s')


def main(args=None):
    rclpy.init(args=args)
    node = SpeedPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
