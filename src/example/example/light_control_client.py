#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_srvs.srv import SetBool


class LedControlClient(Node):
    def __init__(self):
        super().__init__('led_control_client')
        self.client = self.create_client(SetBool, 'toggle_led')
        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting for service...')
        self.led_state = True
        self.timer = self.create_timer(3.0, self.send_request)

    def send_request(self):
        request = SetBool.Request()
        request.data = self.led_state
        self.get_logger().info(f'Requesting LED: {"ON" if self.led_state else "OFF"}')
        future = self.client.call_async(request)
        future.add_done_callback(self.response_callback)
        self.led_state = not self.led_state

    def response_callback(self, future):
        response = future.result()
        self.get_logger().info(f'Response: {response.message}')


def main(args=None):
    rclpy.init(args=args)
    node = LedControlClient()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
