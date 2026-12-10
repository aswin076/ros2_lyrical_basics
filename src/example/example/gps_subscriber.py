
#!/usr/bin/env python3

import rclpy
import math
from rclpy.node import Node
from geometry_msgs.msg import Point


class GpsSubscriber(Node):

    def __init__(self):
        super().__init__('gps_subscriber')

        self.subscription = self.create_subscription(
            Point,
            'gps_location',
            self.listener_callback,
            10
        )

    def listener_callback(self, msg):

        distance = round(
            math.sqrt(msg.x ** 2 + msg.y ** 2), 2
        )

        if distance > 10.0:
            self.get_logger().error(
                f'OUT OF RANGE! Distance: {distance}m from base'
            )

        elif distance > 5.0:
            self.get_logger().warning(
                f'FAR from base! Distance: {distance}m'
            )

        else:
            self.get_logger().info(
                f'Near base -> Distance: {distance}m | '
                f'X: {msg.x}, Y: {msg.y}'
            )


def main(args=None):
    rclpy.init(args=args)

    node = GpsSubscriber()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()

