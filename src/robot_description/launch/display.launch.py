from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import PathJoinSubstitution, Command
from launch_ros.substitutions import FindPackageShare
from launch_ros.actions import Node

def generate_launch_description():
    pkg_share = FindPackageShare(package='robot_description').find('robot_description')
    xacro_file = PathJoinSubstitution([pkg_share, 'urdf', 'core_robot.xacro.urdf'])
    
    # Process xacro to URDF
    urdf_file = Command(['xacro ', xacro_file])

    # Use gazebo_ros launch
    gazebo_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([
                FindPackageShare('gazebo_ros'),
                'launch',
                'gazebo.launch.py'
            ])
        )
    )

    # Publish robot state
    robot_state_pub = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{
            'robot_description': urdf_file,
            'use_sim_time': True,
        }],
        output='screen',
    )

    # Spawn robot from topic
    spawn_robot = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=[
            '-topic', 'robot_description',
            '-entity', 'robot',
        ],
        output='screen',
    )

    return LaunchDescription([
        gazebo_launch,
        robot_state_pub,
        spawn_robot,
    ])
