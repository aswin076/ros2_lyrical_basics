
#!/usr/bin/env python3

import rclpy
import json

from rclpy.node import Node
from std_msgs.msg import String


class SensorMonitor(Node):

    def __init__(self):
        super().__init__('sensor_monitor')

        # Create subscriber
        self.subscription = self.create_subscription(
            String,
            '/industrial/sensor_data',
            self.sensor_callback,
            10
        )

        self.get_logger().info(
            'Industrial Sensor Monitoring Started'
        )

    def sensor_callback(self, msg):

        try:
            # Convert JSON string into dictionary
            data = json.loads(msg.data)

            # Display sensor readings
            self.get_logger().info(
                f"""
                -------- SENSOR MONITOR --------
                Temperature : {data['temperature']} °C
                Pressure    : {data['pressure']} bar
                Vibration   : {data['vibration']} mm/s
                Humidity    : {data['humidity']} %
                --------------------------------
                """
            )

        except (json.JSONDecodeError, KeyError, TypeError):
            self.get_logger().error(
                'Invalid sensor message received!'
            )


def main(args=None):

    rclpy.init(args=args)

    node = SensorMonitor()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
