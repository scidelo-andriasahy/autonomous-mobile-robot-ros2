from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare
from launch_ros.actions import Node

def generate_launch_description():
    # Include the display launch (Gazebo + robot spawn)
    display_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([
                FindPackageShare('robot_description'),
                'launch',
                'display.launch.py'
            ])
        )
    )

    # Launch the teleop node
    teleop_node = Node(
        package='robot_teleop',
        executable='teleop',
        output='screen',
    )

    return LaunchDescription([
        display_launch,
        teleop_node,
    ])
