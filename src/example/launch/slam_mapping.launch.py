#!/usr/bin/env python3
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, TimerAction
from launch.launch_description_sources import PythonLaunchDescriptionSource


def generate_launch_description():
    package_name = "example"
    package_share = get_package_share_directory(package_name)

    sim_launch = os.path.join(package_share, "launch", "gazebo_bot.launch.py")
    slam_rviz_config = os.path.join(package_share, "rviz", "slam.rviz")
    slam_params = os.path.join(
        package_share, "config", "mapper_params_online_async.yaml"
    )
    slam_launch = os.path.join(
        get_package_share_directory("slam_toolbox"),
        "launch",
        "online_async_launch.py",
    )

    simulation = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(sim_launch),
        launch_arguments={"rviz_config": slam_rviz_config}.items(),
    )

    slam_toolbox = TimerAction(
        period=5.0,
        actions=[
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(slam_launch),
                launch_arguments={
                    "slam_params_file": slam_params,
                    "use_sim_time": "true",
                }.items(),
            )
        ],
    )

    return LaunchDescription([simulation, slam_toolbox])
