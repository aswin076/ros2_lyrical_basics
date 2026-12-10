#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class SpeedSubscriber(Node):
    def __init__(self):
        super().__init__('speed_subscriber')
        self.subscription = self.create_subscription(
            Twist, 'cmd_vel', self.listener_callback, 10)

    def listener_callback(self, msg):
        speed = msg.linear.x
        turn = msg.angular.z
        if speed < 0.1:
            self.get_logger().warn(f'STOPPED! Speed: {speed} m/s')
        elif speed > 2.0:
            self.get_logger().error(f'TOO FAST! Speed: {speed} m/s - Slow down!')
        else:
            self.get_logger().info(
                f'Moving -> Speed: {speed} m/s | Turn: {turn} rad/s')


def main(args=None):
    rclpy.init(args=args)
    node = SpeedSubscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
