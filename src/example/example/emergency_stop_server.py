#!/usr/bin/env python3
import rclpy
import random
from rclpy.node import Node
from std_srvs.srv import SetBool
from geometry_msgs.msg import Twist


class EmergencyStopServer(Node):
    def __init__(self):
        super().__init__('emergency_stop_server')
        self.srv = self.create_service(
            SetBool, 'emergency_stop', self.stop_callback)
        self.publisher_ = self.create_publisher(Twist, 'cmd_vel', 10)
        self.stopped = False
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.get_logger().info('Service server ready: emergency_stop')

    def timer_callback(self):
        msg = Twist()
        if self.stopped:
            msg.linear.x = 0.0
            msg.angular.z = 0.0
            self.get_logger().warn('STOPPED - Robot not moving')
        else:
            msg.linear.x = round(random.uniform(0.5, 2.0), 2)
            msg.angular.z = round(random.uniform(-1.0, 1.0), 2)
            self.get_logger().info(
                f'Moving -> linear: {msg.linear.x} m/s | angular: {msg.angular.z} rad/s')
        self.publisher_.publish(msg)

    def stop_callback(self, request, response):
        self.stopped = request.data
        if self.stopped:
            response.success = True
            response.message = 'Emergency STOP activated!'
            self.get_logger().error('EMERGENCY STOP!')
        else:
            response.success = True
            response.message = 'Emergency stop released, robot moving again'
            self.get_logger().info('Stop released - resuming movement')
        return response


def main(args=None):
    rclpy.init(args=args)
    node = EmergencyStopServer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
