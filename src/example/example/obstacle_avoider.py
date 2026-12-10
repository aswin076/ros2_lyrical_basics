#!/usr/bin/env python3
import math
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist


class ObstacleAvoider(Node):
    def __init__(self):
        super().__init__("obstacle_avoider")
        self.cmd_pub = self.create_publisher(Twist, "/cmd_vel", 10)
        self.scan_sub = self.create_subscription(
            LaserScan, "/scan", self.scan_callback, 10
        )
        self.safe_distance = 0.65  # meters
        self.forward_speed = 0.3   # m/s
        self.turn_speed = 0.6      # rad/s

    def scan_callback(self, msg: LaserScan):
        # Front sector: indices around 0 rad (middle of [-pi, pi] array)
        n = len(msg.ranges)
        if n == 0:
            return

        mid = n // 2
        cone = n // 12  # ~30 degrees on each side of center
        front_ranges = [
            r for r in msg.ranges[mid - cone : mid + cone]
            if not math.isinf(r) and not math.isnan(r) and r > msg.range_min
        ]

        min_front = min(front_ranges) if front_ranges else float("inf")

        cmd = Twist()
        if min_front < self.safe_distance:
            cmd.linear.x = 0.0
            cmd.angular.z = self.turn_speed
        else:
            cmd.linear.x = self.forward_speed
            cmd.angular.z = 0.0

        self.cmd_pub.publish(cmd)


def main(args=None):
    rclpy.init(args=args)
    node = ObstacleAvoider()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.cmd_pub.publish(Twist())  # Stop robot on exit
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()