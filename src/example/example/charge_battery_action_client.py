#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from bot_pkg.action import ChargeBattery


class ChargeBatteryActionClient(Node):
    def __init__(self):
        super().__init__('charge_battery_action_client')
        self.client = ActionClient(self, ChargeBattery, 'charge_battery')
        self.client.wait_for_server()
        self.send_goal(100)

    def send_goal(self, target):
        goal_msg = ChargeBattery.Goal()
        goal_msg.target_percentage = target
        self.get_logger().info(f'Sending goal: charge to {target}%')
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
        level = feedback_msg.feedback.current_percentage
        self.get_logger().info(f'Feedback: battery at {level}%')

    def result_callback(self, future):
        result = future.result().result
        self.get_logger().info(f'Charging done in {result.time_elapsed}s')


def main(args=None):
    rclpy.init(args=args)
    node = ChargeBatteryActionClient()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
