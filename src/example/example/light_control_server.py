#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_srvs.srv import SetBool
from std_msgs.msg import Bool


class LedControlServer(Node):
    def __init__(self):
        super().__init__('led_control_server')
        self.srv = self.create_service(
            SetBool, 'toggle_led', self.led_callback)
        self.publisher_ = self.create_publisher(Bool, 'led_state', 10)
        self.led_on = False
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.get_logger().info('Service server ready: toggle_led')

    def timer_callback(self):
        msg = Bool()
        msg.data = self.led_on
        self.publisher_.publish(msg)
        if self.led_on:
            self.get_logger().info('LED: ON')
        else:
            self.get_logger().warn('LED: OFF')

    def led_callback(self, request, response):
        self.led_on = request.data
        if self.led_on:
            response.success = True
            response.message = 'LED turned ON'
            self.get_logger().info('LED switched ON')
        else:
            response.success = True
            response.message = 'LED turned OFF'
            self.get_logger().warn('LED switched OFF')
        return response


def main(args=None):
    rclpy.init(args=args)
    node = LedControlServer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
