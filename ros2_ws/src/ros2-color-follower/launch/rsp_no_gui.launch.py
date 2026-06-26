import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node
import xacro


def generate_launch_description():
    pkg_name = "diff_robot"
    subpath_to_description = "description/core_robot.xacro.urdf"
    full_path_to_description = os.path.join(
        get_package_share_directory(pkg_name), subpath_to_description)

    xacro_description_file = xacro.process_file(full_path_to_description).toxml()

    rspLaunchFile = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': xacro_description_file}]
    )

    return LaunchDescription([rspLaunchFile])
