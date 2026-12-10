#!/usr/bin/env python3
import rclpy
import random
from rclpy.node import Node
from geometry_msgs.msg import Point


class GpsPublisher(Node):
    def __init__(self):
        super().__init__('gps_publisher')
        self.publisher_ = self.create_publisher(Point, 'gps_location', 10)
        self.timer = self.create_timer(1.5, self.timer_callback)
        self.x = 0.0
        self.y = 0.0

    def timer_callback(self):
        self.x += round(random.uniform(-2.0, 2.0), 2)
        self.y += round(random.uniform(-2.0, 2.0), 2)
        msg = Point()
        msg.x = self.x
        msg.y = self.y
        msg.z = 0.0
        self.publisher_.publish(msg)
        self.get_logger().info(f'GPS -> X: {self.x}, Y: {self.y}')


def main(args=None):
    rclpy.init(args=args)
    node = GpsPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
