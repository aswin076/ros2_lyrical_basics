#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_srvs.srv import Trigger
from std_msgs.msg import Int32


class BatteryResetServer(Node):
    def __init__(self):
        super().__init__('battery_reset_server')
        self.srv = self.create_service(
            Trigger, 'reset_battery', self.reset_callback)
        self.publisher_ = self.create_publisher(Int32, 'battery_level', 10)
        self.battery = 100
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.get_logger().info('Service server ready: reset_battery')

    def timer_callback(self):
        msg = Int32()
        msg.data = self.battery
        self.publisher_.publish(msg)
        self.get_logger().info(f'Battery: {self.battery}%')
        self.battery -= 5
        if self.battery < 0:
            self.battery = 0

    def reset_callback(self, request, response):
        old_level = self.battery
        self.battery = 100
        response.success = True
        response.message = f'Battery reset from {old_level}% to 100%'
        self.get_logger().info(response.message)
        return response


def main(args=None):
    rclpy.init(args=args)
    node = BatteryResetServer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
