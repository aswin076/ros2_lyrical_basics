#!/usr/bin/env python3
import rclpy
import time
import random
from rclpy.node import Node
from rclpy.action import ActionServer
from bot_pkg.action import ScanArea


class ScanAreaActionServer(Node):
    def __init__(self):
        super().__init__('scan_area_action_server')
        self.action_server = ActionServer(
            self, ScanArea, 'scan_area', self.execute_callback)
        self.get_logger().info('Action server ready: scan_area')

    def execute_callback(self, goal_handle):
        radius = goal_handle.request.scan_radius
        self.get_logger().info(f'Scanning area with radius {radius}m')
        feedback_msg = ScanArea.Feedback()
        objects_found = 0
        angle = 0.0
        step = 30.0

        while angle < 360.0:
            angle += step
            if angle > 360.0:
                angle = 360.0
            feedback_msg.current_angle = angle
            goal_handle.publish_feedback(feedback_msg)

            if random.random() > 0.6:
                objects_found += 1
                self.get_logger().warn(
                    f'Object detected at {angle} degrees! Total: {objects_found}')
            else:
                self.get_logger().info(f'Scanning: {angle} degrees - clear')
            time.sleep(0.8)

        goal_handle.succeed()
        result = ScanArea.Result()
        result.success = True
        result.objects_found = objects_found
        self.get_logger().info(
            f'Scan complete! Found {objects_found} objects in {radius}m radius')
        return result


def main(args=None):
    rclpy.init(args=args)
    node = ScanAreaActionServer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
