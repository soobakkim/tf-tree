from launch import LaunchDescription
from launch_ros.actions import Node
import math

def generate_launch_description():
    # 각도(degree)를 라디안(radian)으로 변환
    # 전방/좌/우 카메라 Pitch: 아래로 30도
    cam_pitch = -math.radians(30)
    # 좌측 카메라 Yaw: 왼쪽으로 45도
    left_cam_yaw = math.radians(45)
    # 우측 카메라 Yaw: 오른쪽으로 45도
    right_cam_yaw = -math.radians(45)

    return LaunchDescription([
        # 1. base_footprint -> base_link
        # 설명: 지면에서 차량 뒷바퀴 축 중심까지의 높이(지상고)
        Node(
            package='tf2_ros',
            executable='static_transform_publisher',
            name='base_footprint_to_base_link',
            arguments=['0', '0', '0.11', '0', '0', '0', 'base_footprint', 'base_link']
        ),

        # 2. base_link -> lidar_link
        Node(
            package='tf2_ros',
            executable='static_transform_publisher',
            name='base_link_to_lidar_link',
            arguments=['0.68', '0', '0.5', '0', '0', '0', 'base_link', 'lidar_link']
        ),

        # 3. base_link -> front_camera_link (중심 카메라)
        Node(
            package='tf2_ros',
            executable='static_transform_publisher',
            name='base_link_to_front_camera_link',
            # x, y, z, yaw, pitch, roll
            arguments=['0.8', '0', '0.8', '0', str(cam_pitch), '0', 'base_link', 'front_camera_link']
        ),

        # 4. base_link -> left_camera_link (좌측 카메라)
        Node(
            package='tf2_ros',
            executable='static_transform_publisher',
            name='base_link_to_left_camera_link',
            # x, y, z, yaw, pitch, roll
            arguments=['0.8', '0.11', '0.5', str(left_cam_yaw), str(cam_pitch), '0', 'base_link', 'left_camera_link']
        ),

        # 5. base_link -> right_camera_link (우측 카메라)
        Node(
            package='tf2_ros',
            executable='static_transform_publisher',
            name='base_link_to_right_camera_link',
            # x, y, z, yaw, pitch, roll
            arguments=['0.8', '-0.11', '0.5', str(right_cam_yaw), str(cam_pitch), '0', 'base_link', 'right_camera_link']
        ),

        # 6. base_link -> imu_link
        Node(
            package='tf2_ros',
            executable='static_transform_publisher',
            name='base_link_to_imu_link',
            arguments=['0.46', '0', '0.68', '0', '0', '0', 'base_link', 'imu_link']
        ),

        # 7. base_link -> gps_link (임시값)
        # TODO: GPS의 실제 장착 위치(x, y, z)와 회전(roll, pitch, yaw) 값으로 반드시 수정해야 합니다.
        Node(
            package='tf2_ros',
            executable='static_transform_publisher',
            name='base_link_to_gps_link',
            arguments=['0', '0', '0', '0', '0', '0', 'base_link', 'gps_link']
        ),
    ])
