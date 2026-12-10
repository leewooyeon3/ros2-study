from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='my_first_pkg',
            executable='talker',
            name='patrol_robot_1',
            output='screen',
            parameters=[{
                'robot_name': 'inspector_01',
                'publish_period': 1.0,
            }],
        ),
        Node(
            package='my_first_pkg',
            executable='talker',
            name='patrol_robot_2',
            output='screen',
            parameters=[{
                'robot_name': 'inspector_02',
                'publish_period': 2.0,
            }],
        ),
        Node(
            package='my_first_pkg',
            executable='listener',
            name='listener',
            output='screen',
        ),
        Node(
            package='my_first_pkg',
            executable='estop_server',
            name='estop_server',
            output='screen',
        ),
    ])
