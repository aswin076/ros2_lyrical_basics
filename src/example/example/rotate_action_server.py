#!/usr/bin/env python3
import rclpy
import time
from rclpy.node import Node
from rclpy.action import ActionServer
from bot_pkg.action import RotateRobot


class RotateActionServer(Node):
    def __init__(self):
        super().__init__('rotate_action_server')
        self.action_server = ActionServer(
            self, RotateRobot, 'rotate_robot', self.execute_callback)
        self.current_angle = 0.0
        self.get_logger().info('Action server ready: rotate_robot')

    def execute_callback(self, goal_handle):
        target = goal_handle.request.target_angle
        self.get_logger().info(f'Rotating to {target} degrees')
        feedback_msg = RotateRobot.Feedback()
        step = 15.0

        while abs(target - self.current_angle) > 1.0:
            if target > self.current_angle:
                self.current_angle += min(step, target - self.current_angle)
            else:
                self.current_angle -= min(step, self.current_angle - target)

            self.current_angle = round(self.current_angle, 2)
            feedback_msg.current_angle = self.current_angle
            goal_handle.publish_feedback(feedback_msg)
            self.get_logger().info(f'Rotating: {self.current_angle} degrees')
            time.sleep(0.5)

        goal_handle.succeed()
        result = RotateRobot.Result()
        result.success = True
        result.final_angle = self.current_angle
        self.get_logger().info(f'Rotation complete at {self.current_angle} degrees')
        return result


def main(args=None):
    rclpy.init(args=args)
    node = RotateActionServer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
