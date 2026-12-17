from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():

    hiz1 = LaunchConfiguration('hiz1')
    hiz2 = LaunchConfiguration('hiz2')

    return LaunchDescription([

        DeclareLaunchArgument(
            'hiz1',
            default_value='2.0'
        ),

        DeclareLaunchArgument(
            'hiz2',
            default_value='3.0'
        ),

        Node(
            package='turtlesim',
            executable='turtlesim_node',
            namespace='kt1',
            name='sim'
        ),

        Node(
            package='turtlesim',
            executable='turtlesim_node',
            namespace='kt2',
            name='sim'
        ),

        Node(
            package='launch_py',
            executable='daire_param',
            namespace='kt1',
            name='daire_param',
            parameters=[{'hiz': hiz1}]
        ),

        Node(
            package='launch_py',
            executable='daire_param',
            namespace='kt2',
            name='daire_param',
            parameters=[{'hiz': hiz2}]
        )
    ])
