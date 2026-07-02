import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node

def generate_launch_description():
    tarkbot_launch_dir = os.path.join(
        get_package_share_directory('tarkbot_robot'), 'launch')

    # Include EKF launch
    ekf_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(tarkbot_launch_dir, 'ekf_visualization.launch.py')
        )
    )

    # Include sensors launch
    sensors_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(tarkbot_launch_dir, 'sensors.launch.py')
        )
    )

    # RTAB-Map parameters (Localization mode)
    parameters = [{
        'frame_id': 'base_footprint',
        'subscribe_depth': True,
        'subscribe_scan': True,
        'approx_sync': True,
        'sync_queue_size': 50,
        'topic_queue_size': 50,
        
        # LOCALIZATION MODE PARAMETERS:
        'Mem/IncrementalMemory': 'false', # Disable mapping, only localize
        'Mem/InitWMWithAllNodes': 'true', # Load all nodes to working memory

        # Optimize for 2D mapping using Lidar for occupancy grid
        'Grid/Sensor': '0',
        'Grid/RangeMax': '12.0',
        'Grid/RayTracing': 'true',
        'RGBD/ProximityBySpace': 'true',
        'RGBD/OptimizeFromGraphEnd': 'false',

        # Use ICP (Lidar) for registration refinement
        'Reg/Strategy': '1',
        'Reg/Force3DoF': 'true',
        'RGBD/NeighborLinkRefining': 'true',
        'Icp/VoxelSize': '0.05',
        'Icp/MaxCorrespondenceDistance': '0.3',
    }]

    # RTAB-Map node
    rtabmap_node = Node(
        package='rtabmap_slam', executable='rtabmap', output='screen',
        parameters=parameters,
        remappings=[
            ('rgb/image', '/camera/camera/color/image_raw'),
            ('rgb/camera_info', '/camera/camera/color/camera_info'),
            ('depth/image', '/camera/camera/aligned_depth_to_color/image_raw'),
            ('scan', '/scan'),
            ('odom', '/odometry/filtered'),
        ]
        # NO '-d' argument in localization mode! We want to load the saved map.
    )

    return LaunchDescription([
        ekf_launch,
        sensors_launch,
        rtabmap_node
    ])
