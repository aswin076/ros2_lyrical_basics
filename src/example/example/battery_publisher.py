#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32


class BatteryPublisher(Node):
    def __init__(self):
        super().__init__('battery_publisher')
        self.publisher_ = self.create_publisher(Int32, 'battery_level', 10)
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.battery = 100

    def timer_callback(self):
        msg = Int32()
        msg.data = self.battery
        self.publisher_.publish(msg)
        self.get_logger().info(f'Battery: {self.battery}%')
        self.battery -= 1
        if self.battery < 0:
            self.battery = 100


def main(args=None):
    rclpy.init(args=args)
    node = BatteryPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
