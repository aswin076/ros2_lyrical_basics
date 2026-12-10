#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_srvs.srv import SetBool


class MotorClient(Node):
    def __init__(self):
        super().__init__('motor_client')
        self.client = self.create_client(SetBool, 'toggle_motor')
        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting for service...')
        self.motor_state = True
        self.timer = self.create_timer(3.0, self.send_request)

    def send_request(self):
        request = SetBool.Request()
        request.data = self.motor_state
        self.get_logger().info(f'Requesting motor: {"ON" if self.motor_state else "OFF"}')
        future = self.client.call_async(request)
        future.add_done_callback(self.response_callback)
        self.motor_state = not self.motor_state

    def response_callback(self, future):
        response = future.result()
        self.get_logger().info(f'Response: {response.message}')


def main(args=None):
    rclpy.init(args=args)
    node = MotorClient()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
