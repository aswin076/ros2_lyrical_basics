#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_srvs.srv import Trigger


class CalibrateSensorClient(Node):
    def __init__(self):
        super().__init__('calibrate_sensor_client')
        self.client = self.create_client(Trigger, 'calibrate_sensor')
        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting for service...')
        self.send_request()

    def send_request(self):
        request = Trigger.Request()
        self.get_logger().info('Requesting sensor calibration...')
        future = self.client.call_async(request)
        future.add_done_callback(self.response_callback)

    def response_callback(self, future):
        response = future.result()
        self.get_logger().info(f'Response: {response.message}')


def main(args=None):
    rclpy.init(args=args)
    node = CalibrateSensorClient()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
