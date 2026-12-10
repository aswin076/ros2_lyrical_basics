
#!/usr/bin/env python3

import rclpy
import json
import random

from rclpy.node import Node
from std_msgs.msg import String


class IndustrialSensorPublisher(Node):

    def __init__(self):
        super().__init__('industrial_sensor_publisher')

        # Create publisher
        self.publisher = self.create_publisher(
            String,
            '/industrial/sensor_data',
            10
        )

        # Publish every second
        self.timer = self.create_timer(
            1.0,
            self.publish_sensor_data
        )

        self.get_logger().info(
            'Industrial Sensor Publisher Started'
        )

    def publish_sensor_data(self):

        # Generate simulated industrial readings
        sensor_data = {
            "temperature": round(random.uniform(25, 100), 2),
            "pressure": round(random.uniform(3, 12), 2),
            "vibration": round(random.uniform(1, 9), 2),
            "humidity": round(random.uniform(25, 95), 2)
        }

        # Convert dictionary into JSON string
        msg = String()
        msg.data = json.dumps(sensor_data)

        # Publish message
        self.publisher.publish(msg)

        self.get_logger().info(
            f'Published: {msg.data}'
        )


def main(args=None):

    rclpy.init(args=args)

    node = IndustrialSensorPublisher()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
