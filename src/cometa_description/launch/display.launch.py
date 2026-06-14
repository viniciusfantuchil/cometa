from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import Command, LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    pkg_share = FindPackageShare('cometa_description')

    model_arg = DeclareLaunchArgument(
        name='model',
        default_value=PathJoinSubstitution([pkg_share, 'urdf', 'cometa.urdf.xacro']),
        description='Caminho para o arquivo xacro do robô'
    )

    use_sim_time_arg = DeclareLaunchArgument(
        name='use_sim_time',
        default_value='false',
        description='Usar relógio de simulação (true a partir do Gazebo, M2)'
    )
    use_sim_time = LaunchConfiguration('use_sim_time')

    robot_description = ParameterValue(
        Command(['xacro ', LaunchConfiguration('model')]),
        value_type=str
    )

    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{
            'robot_description': robot_description,
            'use_sim_time': use_sim_time,
        }]
    )

    # joint_state_publisher_node = Node(
    #     package='joint_state_publisher',
    #     executable='joint_state_publisher',
    #     parameters=[{'use_sim_time': use_sim_time}]
    # )

    foxglove_bridge_node = Node(
        package='foxglove_bridge',
        executable='foxglove_bridge',
        parameters=[{'use_sim_time': use_sim_time}]
    )

    return LaunchDescription([
        model_arg,
        use_sim_time_arg,
        robot_state_publisher_node,
        #joint_state_publisher_node,
        foxglove_bridge_node,
    ])
