from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    action_executables = [
        'countdown_action_server',
        'countdown_action_client',
        'navigate_action_server',
        'navigate_action_client',
        'charge_battery_action_server',
        'charge_battery_action_client',
        'rotate_action_server',
        'rotate_action_client',
        'pick_place_action_server',
        'pick_place_action_client',
        'patrol_action_server',
        'patrol_action_client',
        'scan_area_action_server',
        'scan_area_action_client',
        'fibonacci_action_server',
        'fibonacci_action_client',
    ]

    nodes = [
        Node(
            package='example',
            executable=exe,
            name=exe,
            output='screen',
            emulate_tty=True,
        )
        for exe in action_executables
    ]

    return LaunchDescription(nodes)
