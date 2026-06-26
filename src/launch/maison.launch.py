import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
import xacro


def generate_launch_description():
    pkg_name = "diff_robot"
    subpath_to_description = "description/core_robot.xacro.urdf"

    full_path_to_description = os.path.join(get_package_share_directory(pkg_name), subpath_to_description)
    xacro_description_file = xacro.process_file(full_path_to_description).toxml()

    world_file = os.path.join(get_package_share_directory(pkg_name), 'world', 'maison.world')

    rspLaunchFile = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': xacro_description_file,
                     'use_sim_time': True}]
    )

    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([os.path.join(
            get_package_share_directory('gazebo_ros'), 'launch'), '/gazebo.launch.py']),
        launch_arguments={'world': world_file}.items()
    )

    spawn_entity = Node(
    package='gazebo_ros', 
    executable='spawn_entity.py',
    arguments=[
        '-topic', 'robot_description', 
        '-entity', 'my_bot',
        '-x', '0.0',
        '-y', '0.0',
        '-z', '0.0',
        '-R', '0.0',
        '-P', '0.0',
        '-Y', '0.0'
    ],
    output='screen'
)

    return LaunchDescription([
        gazebo,
        spawn_entity,
        rspLaunchFile
    ])