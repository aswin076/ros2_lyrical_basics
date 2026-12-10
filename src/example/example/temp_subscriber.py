#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64


class TempSubscriber(Node):
    def __init__(self):
        super().__init__('temp_subscriber')
        self.subscription = self.create_subscription(
            Float64, 'temperature', self.listener_callback, 10)

    def listener_callback(self, msg):
        if msg.data > 40.0:
            self.get_logger().warning(f'HIGH TEMP ALERT: {msg.data} °C')
        else:
            self.get_logger().info(f'Temperature OK: {msg.data} °C')


def main(args=None):
    rclpy.init(args=args)
    node = TempSubscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
