#!/usr/bin/env python3
import rclpy
import time
from rclpy.node import Node
from rclpy.action import ActionServer
from bot_pkg.action import PickAndPlace


class PickPlaceActionServer(Node):
    def __init__(self):
        super().__init__('pick_place_action_server')
        self.action_server = ActionServer(
            self, PickAndPlace, 'pick_and_place', self.execute_callback)
        self.get_logger().info('Action server ready: pick_and_place')

    def execute_callback(self, goal_handle):
        obj = goal_handle.request.object_name
        self.get_logger().info(f'Pick and place: {obj}')
        feedback_msg = PickAndPlace.Feedback()

        steps = ['Approaching', 'Gripping', 'Lifting', 'Moving', 'Placing', 'Releasing']
        for step in steps:
            feedback_msg.current_step = f'{step} {obj}'
            goal_handle.publish_feedback(feedback_msg)
            self.get_logger().info(f'Step: {step} {obj}')
            time.sleep(1.5)

        goal_handle.succeed()
        result = PickAndPlace.Result()
        result.success = True
        result.message = f'{obj} placed successfully!'
        self.get_logger().info(result.message)
        return result


def main(args=None):
    rclpy.init(args=args)
    node = PickPlaceActionServer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
