from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    service_executables = [
        'motor_server',
        'motor_client',
        'service_server',
        'service_client',
        'battery_reset_server',
        'battery_reset_client',
        'calibrate_sensor_server',
        'calibrate_sensor_client',
        'emergency_stop_server',
        'emergency_stop_client',
        'led_control_server',
        'led_control_client',
        'server',
        'client',
    ]

    nodes = [
        Node(
            package='example',
            executable=exe,
            name=exe,
            output='screen',
            emulate_tty=True,
        )
        for exe in service_executables
    ]

    return LaunchDescription(nodes)
