#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from bot_pkg.action import ScanArea


class ScanAreaActionClient(Node):
    def __init__(self):
        super().__init__('scan_area_action_client')
        self.client = ActionClient(self, ScanArea, 'scan_area')
        self.client.wait_for_server()
        self.send_goal(5.0)

    def send_goal(self, radius):
        goal_msg = ScanArea.Goal()
        goal_msg.scan_radius = radius
        self.get_logger().info(f'Sending goal: scan {radius}m radius')
        future = self.client.send_goal_async(
            goal_msg, feedback_callback=self.feedback_callback)
        future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().error('Goal rejected')
            return
        self.get_logger().info('Goal accepted')
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self.result_callback)

    def feedback_callback(self, feedback_msg):
        angle = feedback_msg.feedback.current_angle
        self.get_logger().info(f'Feedback: scanning at {angle} degrees')

    def result_callback(self, future):
        result = future.result().result
        self.get_logger().info(f'Scan done! Objects found: {result.objects_found}')


def main(args=None):
    rclpy.init(args=args)
    node = ScanAreaActionClient()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
