#!/usr/bin/env python3
import rclpy
import random
from rclpy.node import Node
from std_msgs.msg import Float64


class TempPublisher(Node):
    def __init__(self):
        super().__init__('temp_publisher')
        self.publisher_ = self.create_publisher(Float64, 'temperature', 10)
        self.timer = self.create_timer(2.0, self.timer_callback)

    def timer_callback(self):
        msg = Float64()
        msg.data = round(random.uniform(20.0, 45.0), 2)
        self.publisher_.publish(msg)
        self.get_logger().info(f'Temperature: {msg.data} °C')


def main(args=None):
    rclpy.init(args=args)
    node = TempPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
