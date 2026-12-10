#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_srvs.srv import SetBool


class MotorServer(Node):
    def __init__(self):
        super().__init__('motor_server')
        self.srv = self.create_service(
            SetBool, 'toggle_motor', self.motor_callback)
        self.motor_on = False
        self.get_logger().info('Service server ready: toggle_motor')

    def motor_callback(self, request, response):
        self.motor_on = request.data
        if self.motor_on:
            response.success = True
            response.message = 'Motor turned ON'
            self.get_logger().info('Motor ON')
        else:
            response.success = True
            response.message = 'Motor turned OFF'
            self.get_logger().warning('Motor OFF')
        return response


def main(args=None):
    rclpy.init(args=args)
    node = MotorServer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
