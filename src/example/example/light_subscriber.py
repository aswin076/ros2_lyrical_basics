
#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64


class LightSubscriber(Node):

    def __init__(self):
        super().__init__('light_subscriber')

        self.subscription = self.create_subscription(
            Float64,
            'light_sensor',
            self.listener_callback,
            10
        )

    def listener_callback(self, msg):
        lux = msg.data

        if lux < 50.0:
            self.get_logger().error(
                f'DARK! {lux:.2f} lux - Turn on headlights!'
            )

        elif lux < 300.0:
            self.get_logger().warning(
                f'DIM: {lux:.2f} lux - Low visibility'
            )

        elif lux < 700.0:
            self.get_logger().info(
                f'NORMAL: {lux:.2f} lux - Good lighting'
            )

        else:
            self.get_logger().warning(
                f'BRIGHT: {lux:.2f} lux - Camera may overexpose'
            )


def main(args=None):
    rclpy.init(args=args)

    node = LightSubscriber()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()

