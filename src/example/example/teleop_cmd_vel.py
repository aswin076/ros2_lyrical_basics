#!/usr/bin/env python3
import sys
import termios
import tty

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

INSTRUCTIONS = """
Control Your 3-Wheel Robot:
---------------------------
   W : Forward
   S : Backward
   A : Turn Left
   D : Turn Right
   X / Space : Stop
   Q : Quit
"""


def get_key():
    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    try:
        tty.setraw(fd)
        key = sys.stdin.read(1)
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
    return key


class TeleopCmdVel(Node):
    def __init__(self):
        super().__init__("teleop_cmd_vel")
        self.publisher_ = self.create_publisher(Twist, "/cmd_vel", 10)
        self.linear_speed = 0.4   # m/s
        self.angular_speed = 0.8  # rad/s

    def publish_vel(self, linear_x: float, angular_z: float):
        msg = Twist()
        msg.linear.x = linear_x
        msg.angular.z = angular_z
        self.publisher_.publish(msg)

    def run(self):
        print(INSTRUCTIONS)
        try:
            while rclpy.ok():
                key = get_key().lower()
                if key == "w":
                    self.publish_vel(self.linear_speed, 0.0)
                elif key == "s":
                    self.publish_vel(-self.linear_speed, 0.0)
                elif key == "a":
                    self.publish_vel(0.0, self.angular_speed)
                elif key == "d":
                    self.publish_vel(0.0, -self.angular_speed)
                elif key in ("x", " "):
                    self.publish_vel(0.0, 0.0)
                elif key in ("q", "\x03"):  # q or Ctrl+C
                    self.publish_vel(0.0, 0.0)
                    break
        except Exception as e:
            self.get_logger().error(f"Teleop error: {e}")
        finally:
            self.publish_vel(0.0, 0.0)


def main(args=None):
    rclpy.init(args=args)
    node = TeleopCmdVel()
    node.run()
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()