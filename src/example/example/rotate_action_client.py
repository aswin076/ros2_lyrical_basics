#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from bot_pkg.action import RotateRobot


class RotateActionClient(Node):
    def __init__(self):
        super().__init__('rotate_action_client')
        self.client = ActionClient(self, RotateRobot, 'rotate_robot')
        self.client.wait_for_server()
        self.send_goal(90.0)

    def send_goal(self, angle):
        goal_msg = RotateRobot.Goal()
        goal_msg.target_angle = angle
        self.get_logger().info(f'Sending goal: rotate to {angle} degrees')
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
        self.get_logger().info(f'Feedback: current angle {angle} degrees')

    def result_callback(self, future):
        result = future.result().result
        self.get_logger().info(f'Final angle: {result.final_angle} degrees')


def main(args=None):
    rclpy.init(args=args)
    node = RotateActionClient()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
