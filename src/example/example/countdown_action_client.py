#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from bot_pkg.action import Countdown


class CountdownActionClient(Node):
    def __init__(self):
        super().__init__('countdown_action_client')
        self.client = ActionClient(self, Countdown, 'countdown')
        self.client.wait_for_server()
        self.send_goal(10)

    def send_goal(self, count):
        goal_msg = Countdown.Goal()
        goal_msg.target_count = count
        self.get_logger().info(f'Sending goal: count down from {count}')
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
        count = feedback_msg.feedback.current_count
        self.get_logger().info(f'Feedback: {count} remaining')

    def result_callback(self, future):
        result = future.result().result
        self.get_logger().info(f'Result: {result.message}')


def main(args=None):
    rclpy.init(args=args)
    node = CountdownActionClient()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
