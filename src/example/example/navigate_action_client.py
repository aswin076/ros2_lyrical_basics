#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from bot_pkg.action import NavigateToPoint


class NavigateActionClient(Node):
    def __init__(self):
        super().__init__('navigate_action_client')
        self.client = ActionClient(self, NavigateToPoint, 'navigate_to_point')
        self.client.wait_for_server()
        self.send_goal(5.0, 3.0)

    def send_goal(self, x, y):
        goal_msg = NavigateToPoint.Goal()
        goal_msg.x = x
        goal_msg.y = y
        self.get_logger().info(f'Sending goal: navigate to ({x}, {y})')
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
        fb = feedback_msg.feedback
        self.get_logger().info(
            f'Feedback: pos=({fb.current_x}, {fb.current_y}) | '
            f'distance={fb.distance_remaining}m')

    def result_callback(self, future):
        result = future.result().result
        self.get_logger().info(f'Reached goal in {result.time_elapsed}s')


def main(args=None):
    rclpy.init(args=args)
    node = NavigateActionClient()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
