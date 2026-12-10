#!/usr/bin/env python3
import rclpy
import time
from rclpy.node import Node
from rclpy.action import ActionServer
from bot_pkg.action import ChargeBattery


class ChargeBatteryActionServer(Node):
    def __init__(self):
        super().__init__('charge_battery_action_server')
        self.action_server = ActionServer(
            self, ChargeBattery, 'charge_battery', self.execute_callback)
        self.battery_level = 20
        self.get_logger().info('Action server ready: charge_battery')
        self.get_logger().warn(f'Current battery: {self.battery_level}%')

    def execute_callback(self, goal_handle):
        target = goal_handle.request.target_percentage
        self.get_logger().info(f'Charging battery to {target}%')
        feedback_msg = ChargeBattery.Feedback()
        start_time = time.time()

        while self.battery_level < target:
            self.battery_level += 5
            if self.battery_level > target:
                self.battery_level = target
            feedback_msg.current_percentage = self.battery_level
            goal_handle.publish_feedback(feedback_msg)
            self.get_logger().info(f'Charging: {self.battery_level}%')
            time.sleep(1.0)

        goal_handle.succeed()
        result = ChargeBattery.Result()
        result.success = True
        result.time_elapsed = round(time.time() - start_time, 2)
        self.get_logger().info(
            f'Battery fully charged to {target}% in {result.time_elapsed}s')
        return result


def main(args=None):
    rclpy.init(args=args)
    node = ChargeBatteryActionServer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
