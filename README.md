# Cometa — AMR autônomo (ROS 2 Jazzy)

Robô móvel autônomo construído do zero para dominar o stack moderno de robótica,
da simulação ao hardware real. Começa diff-drive e evolui para 4WD mecanum
(Raspberry Pi Pico + micro-ROS).

## Stack
- **Ubuntu 24.04 + ROS 2 Jazzy** (LTS)
- **Gazebo Harmonic** via `ros_gz`
- **ros2_control** + `gz_ros2_control` (mesma arquitetura do simulador ao hardware)
- **Nav2** (controlador MPPI) + **slam_toolbox**
- **Foxglove** para visualização · **Fast DDS** como middleware
- Nós em Python (Clean Architecture: lógica pura testável + cascas ROS finas)

## Estrutura (monorepo colcon)

Pacotes futuros: `cometa_bringup`, `cometa_gazebo`, `cometa_perception`,
`cometa_navigation`, `cometa_firmware`.

## Roadmap
| Marco | Entrega | Status |
|---|---|---|
| M0 | Ambiente Jazzy + workspace + 1º pacote compilando | ✅ feito |
| M1 | Gêmeo digital em xacro (tf íntegra no Foxglove) | ⏳ próximo |
| M2 | ros2_control + Gazebo + teleop + CI | — |
| M3 | Visão (OpenCV/cv_bridge) com lógica testada | — |
| M4 | SLAM (slam_toolbox) + rosbag2 | — |
| M5 | Navegação autônoma (Nav2) | — |
| M6 | Docker / devcontainer | — |
| M7 | Migração para mecanum (base holonômica) | — |
| M8 | micro-ROS no Pico — robô físico navega | — |

## Como rodar (M0)
```bash
git clone git@github.com:viniciusfantuchil/cometa.git ~/cometa_ws
cd ~/cometa_ws
colcon build
source install/setup.bash
ros2 pkg list | grep cometa
```
