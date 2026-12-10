from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='example',
            executable='sensor_publisher',
            name='industrial_sensor_publisher',
            output='screen',
            emulate_tty=True,
        ),
        Node(
            package='example',
            executable='sensor_subscriber',
            name='sensor_monitor',
            output='screen',
            emulate_tty=True,
        ),
        Node(
            package='example',
            executable='speed_publisher',
            name='speed_publisher',
            output='screen',
            emulate_tty=True,
        ),
        Node(
            package='example',
            executable='speed_subscriber',
            name='speed_subscriber',
            output='screen',
            emulate_tty=True,
        ),
    ])
