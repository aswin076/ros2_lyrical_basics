#!/usr/bin/env python3
import rclpy
import time
import math
from rclpy.node import Node
from rclpy.action import ActionServer
from bot_pkg.action import NavigateToPoint


class NavigateActionServer(Node):
    def __init__(self):
        super().__init__('navigate_action_server')
        self.action_server = ActionServer(
            self, NavigateToPoint, 'navigate_to_point', self.execute_callback)
        self.current_x = 0.0
        self.current_y = 0.0
        self.get_logger().info('Action server ready: navigate_to_point')

    def execute_callback(self, goal_handle):
        goal_x = goal_handle.request.x
        goal_y = goal_handle.request.y
        self.get_logger().info(f'Navigating to ({goal_x}, {goal_y})')
        feedback_msg = NavigateToPoint.Feedback()
        start_time = time.time()
        step = 0.5

        while True:
            dx = goal_x - self.current_x
            dy = goal_y - self.current_y
            distance = math.sqrt(dx ** 2 + dy ** 2)

            if distance < 0.1:
                break

            ratio = min(step / distance, 1.0)
            self.current_x += dx * ratio
            self.current_y += dy * ratio

            feedback_msg.distance_remaining = round(distance, 2)
            feedback_msg.current_x = round(self.current_x, 2)
            feedback_msg.current_y = round(self.current_y, 2)
            goal_handle.publish_feedback(feedback_msg)
            self.get_logger().info(
                f'Position: ({feedback_msg.current_x}, {feedback_msg.current_y}) | '
                f'Distance: {feedback_msg.distance_remaining}m')
            time.sleep(1.0)

        goal_handle.succeed()
        result = NavigateToPoint.Result()
        result.success = True
        result.time_elapsed = round(time.time() - start_time, 2)
        self.get_logger().info(f'Reached goal in {result.time_elapsed}s')
        return result


def main(args=None):
    rclpy.init(args=args)
    node = NavigateActionServer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
