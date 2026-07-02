import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration

def generate_launch_description():
    nav2_bringup_dir = get_package_share_directory('nav2_bringup')
    pkg_tarkbot_robot = get_package_share_directory('tarkbot_robot')
    
    use_sim_time = LaunchConfiguration('use_sim_time', default='false')
    # Use absolute path for workspace maps, or find a way to resolve it relative to the package
    # Since maps is not in a package but in the workspace root, an absolute path is safest if we know it.
    # However, user's workspace might change. We can default to the workspace absolute path or let user provide it.
    default_map_path = '/home/phongjetson/ptd_workspace/tarkbot_robot_ros2/maps/rtab_map.yaml'
    
    map_yaml_file = LaunchConfiguration('map', default=default_map_path)
    params_file = LaunchConfiguration('params_file', default=os.path.join(pkg_tarkbot_robot, 'config', 'nav2_params.yaml'))

    return LaunchDescription([
        DeclareLaunchArgument(
            'use_sim_time',
            default_value='false',
            description='Use simulation (Gazebo) clock if true'),

        DeclareLaunchArgument(
            'map',
            default_value=default_map_path,
            description='Full path to map yaml file to load'),

        DeclareLaunchArgument(
            'params_file',
            default_value=os.path.join(pkg_tarkbot_robot, 'config', 'nav2_params.yaml'),
            description='Full path to the ROS2 parameters file to use for all launched nodes'),

        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(os.path.join(nav2_bringup_dir, 'launch', 'navigation_launch.py')),
            launch_arguments={
                'use_sim_time': use_sim_time,
                'params_file': params_file}.items(),
        )
    ])
