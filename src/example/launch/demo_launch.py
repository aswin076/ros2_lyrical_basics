import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, SetEnvironmentVariable
from launch.conditions import IfCondition, UnlessCondition
from launch.substitutions import Command, LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    pkg_path = get_package_share_directory('example')

    default_urdf_path = os.path.join(pkg_path, 'urdf', 'four_wheel_car.urdf')
    default_rviz_config_path = os.path.join(pkg_path, 'rviz', 'urdf.rviz')

    # Isolate ROS 2 communication to localhost and domain 42 to prevent WiFi cross-talk
    env_localhost = SetEnvironmentVariable(name='ROS_LOCALHOST_ONLY', value='1')
    env_domain = SetEnvironmentVariable(name='ROS_DOMAIN_ID', value='42')

    model_arg = DeclareLaunchArgument(
        name='model',
        default_value=default_urdf_path,
        description='Absolute path to robot URDF file'
    )

    rvizconfig_arg = DeclareLaunchArgument(
        name='rvizconfig',
        default_value=default_rviz_config_path,
        description='Absolute path to rviz config file'
    )

    gui_arg = DeclareLaunchArgument(
        name='gui',
        default_value='true',
        description='Flag to enable joint_state_publisher GUI slider window'
    )

    robot_description = ParameterValue(
        Command(['cat ', LaunchConfiguration('model')]),
        value_type=str
    )

    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        emulate_tty=True,
        parameters=[{'robot_description': robot_description}],
    )

    # Standard ROS 2 Joint State Publisher GUI
    joint_state_publisher_gui_node = Node(
        package='joint_state_publisher_gui',
        executable='joint_state_publisher_gui',
        name='joint_state_publisher_gui',
        output='screen',
        emulate_tty=True,
        condition=IfCondition(LaunchConfiguration('gui')),
        parameters=[{'robot_description': robot_description}],
    )

    # Headless fallback Joint State Publisher
    joint_state_publisher_node = Node(
        package='joint_state_publisher',
        executable='joint_state_publisher',
        name='joint_state_publisher',
        output='screen',
        emulate_tty=True,
        condition=UnlessCondition(LaunchConfiguration('gui')),
        parameters=[{'robot_description': robot_description}],
    )

    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen',
        emulate_tty=True,
        arguments=['-d', LaunchConfiguration('rvizconfig')],
    )

    return LaunchDescription([
        env_localhost,
        env_domain,
        model_arg,
        rvizconfig_arg,
        gui_arg,
        robot_state_publisher_node,
        joint_state_publisher_gui_node,
        joint_state_publisher_node,
        rviz_node,
    ])
