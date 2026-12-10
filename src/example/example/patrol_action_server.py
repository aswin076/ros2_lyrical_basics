#!/usr/bin/env python3
import rclpy
import time
import random
from rclpy.node import Node
from rclpy.action import ActionServer
from bot_pkg.action import Patrol


class PatrolActionServer(Node):
    def __init__(self):
        super().__init__('patrol_action_server')
        self.action_server = ActionServer(
            self, Patrol, 'patrol', self.execute_callback)
        self.get_logger().info('Action server ready: patrol')

    def execute_callback(self, goal_handle):
        laps = goal_handle.request.number_of_laps
        self.get_logger().info(f'Starting patrol: {laps} laps')
        feedback_msg = Patrol.Feedback()
        total_distance = 0.0
        lap_distance = round(random.uniform(8.0, 15.0), 2)

        for lap in range(1, laps + 1):
            total_distance += lap_distance
            feedback_msg.current_lap = lap
            feedback_msg.distance_covered = round(total_distance, 2)
            goal_handle.publish_feedback(feedback_msg)
            self.get_logger().info(
                f'Lap {lap}/{laps} | Distance: {round(total_distance, 2)}m')
            time.sleep(2.0)

        goal_handle.succeed()
        result = Patrol.Result()
        result.success = True
        result.total_distance = round(total_distance, 2)
        self.get_logger().info(
            f'Patrol complete! {laps} laps, {result.total_distance}m total')
        return result


def main(args=None):
    rclpy.init(args=args)
    node = PatrolActionServer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
