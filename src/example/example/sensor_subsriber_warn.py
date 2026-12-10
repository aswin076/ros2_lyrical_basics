
#!/usr/bin/env python3

import rclpy
import json

from rclpy.node import Node
from std_msgs.msg import String


class IndustrialFaultDetector(Node):

    def __init__(self):
        super().__init__('industrial_fault_detector')

        self.subscription = self.create_subscription(
            String,
            '/industrial/sensor_data',
            self.sensor_callback,
            10
        )

        # Sensor thresholds
        self.thresholds = {
            'temperature': (75, 90),
            'pressure': (8, 10),
            'vibration': (4.5, 7),
            'humidity': (70, 85)
        }

        self.get_logger().info(
            'Industrial Fault Detection Started'
        )

    def check_sensor(self, name, value):

        warning_limit, error_limit = self.thresholds[name]

        if value > error_limit:

            self.get_logger().error(
                f'{name.upper()} CRITICAL ERROR: {value}'
            )

        elif value > warning_limit:

            self.get_logger().warning(
                f'{name.upper()} WARNING: {value}'
            )

        else:

            self.get_logger().info(
                f'{name.upper()} NORMAL: {value}'
            )

    def sensor_callback(self, msg):

        try:
            data = json.loads(msg.data)

            self.get_logger().info(
                '-------- INDUSTRIAL DIAGNOSTICS --------'
            )

            for sensor_name, value in data.items():

                if sensor_name not in self.thresholds:
                    self.get_logger().warning(
                        f'Unknown sensor: {sensor_name}'
                    )
                    continue

                if not isinstance(value, (int, float)):
                    self.get_logger().warning(
                        f'Invalid value for {sensor_name}: {value}'
                    )
                    continue

                self.check_sensor(sensor_name, value)

            self.get_logger().info(
                '-----------------------------------------'
            )

        except (json.JSONDecodeError, TypeError):
            self.get_logger().error(
                'Invalid sensor data received!'
            )


def main(args=None):

    rclpy.init(args=args)

    node = IndustrialFaultDetector()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
