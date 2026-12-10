#!/usr/bin/env python3
import rclpy
import time
from rclpy.node import Node
from rclpy.action import ActionServer
from bot_pkg.action import Countdown


class CountdownActionServer(Node):
    def __init__(self):
        super().__init__('countdown_action_server')
        self.action_server = ActionServer(
            self, Countdown, 'countdown', self.execute_callback)
        self.get_logger().info('Action server ready: countdown')

    def execute_callback(self, goal_handle):
        target = goal_handle.request.target_count
        self.get_logger().info(f'Starting countdown from {target}')
        feedback_msg = Countdown.Feedback()

        for i in range(target, 0, -1):
            feedback_msg.current_count = i
            goal_handle.publish_feedback(feedback_msg)
            self.get_logger().info(f'Countdown: {i}')
            time.sleep(1.0)

        goal_handle.succeed()
        result = Countdown.Result()
        result.success = True
        result.message = f'Countdown from {target} complete!'
        self.get_logger().info(result.message)
        return result


def main(args=None):
    rclpy.init(args=args)
    node = CountdownActionServer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
