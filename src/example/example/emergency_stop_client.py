#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_srvs.srv import SetBool


class EmergencyStopClient(Node):
    def __init__(self):
        super().__init__('emergency_stop_client')
        self.client = self.create_client(SetBool, 'emergency_stop')
        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting for service...')
        self.stopped = False
        self.timer = self.create_timer(5.0, self.send_request)

    def send_request(self):
        self.stopped = not self.stopped
        request = SetBool.Request()
        request.data = self.stopped
        self.get_logger().info(
            f'Sending: {"STOP" if self.stopped else "RESUME"}')
        future = self.client.call_async(request)
        future.add_done_callback(self.response_callback)

    def response_callback(self, future):
        response = future.result()
        self.get_logger().info(f'Response: {response.message}')


def main(args=None):
    rclpy.init(args=args)
    node = EmergencyStopClient()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
