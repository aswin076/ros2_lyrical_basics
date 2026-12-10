#!/usr/bin/env python3
import rclpy
import random
from rclpy.node import Node
from std_srvs.srv import Trigger
from std_msgs.msg import Float64


class CalibrateSensorServer(Node):
    def __init__(self):
        super().__init__('calibrate_sensor_server')
        self.srv = self.create_service(
            Trigger, 'calibrate_sensor', self.calibrate_callback)
        self.publisher_ = self.create_publisher(Float64, 'sensor_reading', 10)
        self.offset = round(random.uniform(-5.0, 5.0), 2)
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.get_logger().info('Service server ready: calibrate_sensor')
        self.get_logger().warn(f'Sensor offset: {self.offset} (needs calibration)')

    def timer_callback(self):
        msg = Float64()
        true_value = round(random.uniform(20.0, 30.0), 2)
        msg.data = round(true_value + self.offset, 2)
        self.publisher_.publish(msg)
        self.get_logger().info(
            f'Sensor: {msg.data} (true: {true_value}, offset: {self.offset})')

    def calibrate_callback(self, request, response):
        old_offset = self.offset
        self.offset = 0.0
        response.success = True
        response.message = f'Calibrated! Offset corrected from {old_offset} to 0.0'
        self.get_logger().info(response.message)
        return response


def main(args=None):
    rclpy.init(args=args)
    node = CalibrateSensorServer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
