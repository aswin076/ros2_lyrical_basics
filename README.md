# ROS 2 Lyrical Basics & Robot Simulation Workspace (`ros2_lyrical_basics`)

A hands-on **ROS 2 Lyrical** learning workspace containing starter nodes, topics, services, custom action interfaces, progressive URDF models, Gazebo Sim worlds, keyboard teleop, obstacle avoidance, and 2D LiDAR SLAM mapping examples—organized to help new ROS 2 developers get started quickly.

*(Note: The surgical delivery digital twin project `hospital_robot` lives in its own repository at [aswin076/Hospital_robot](https://github.com/aswin076/Hospital_robot).)*

---

## Repository Structure

```text
ros2_lyrical_basics/
└── src/
    ├── bot_pkg/      # CMake package defining 6 custom ROS 2 .action interfaces
    ├── example/      # Python ROS 2 tutorials, URDFs, RViz configs, Gazebo worlds & SLAM
    └── test/         # Starter ament_cmake template package + sample pub/sub scripts
```

| Package | Build Type | Purpose |
| :--- | :--- | :--- |
| `bot_pkg` | `ament_cmake` | Generates custom action interfaces (`Countdown`, `NavigateToPoint`, `Patrol`, `PickAndPlace`, `RotateRobot`, `ScanArea`) used by `example` action servers and clients. |
| `example` | `ament_python` | Complete progression of ROS 2 nodes: pub/sub topics, services, actions, URDF models (`01-myfirst` to `07-physics`, 4-wheel car, 3-wheel bot), RViz2 launches, Gazebo Sim bridges, teleop, obstacle avoidance, and `slam_toolbox` mapping. |
| `test` | `ament_cmake` | Minimal ROS 2 package skeleton (`CMakeLists.txt`, `package.xml`, and starter `src/publisher_node.py` & `src/subscriber_node.py`). |

---

## Prerequisites

1. **Ubuntu** with **ROS 2 Lyrical** installed at `/opt/ros/lyrical`.
2. Build & simulation tools (install any missing packages via `sudo apt install`):
   - `python3-colcon-common-extensions`
   - `ros-lyrical-robot-state-publisher`, `ros-lyrical-rviz2`
   - `ros-lyrical-ros-gz-sim`, `ros-lyrical-ros-gz-bridge`
   - `ros-lyrical-slam-toolbox`
   - `ros-lyrical-example-interfaces`, `ros-lyrical-action-tutorials-interfaces`, `ros-lyrical-std-srvs`

---

## Quick Start (Clone, Build & Source)

```bash
# 1. Clone into a workspace folder
git clone https://github.com/aswin076/ros2_lyrical_basics.git ~/ros2_basics_ws
cd ~/ros2_basics_ws

# 2. Source ROS 2 Lyrical
source /opt/ros/lyrical/setup.bash

# 3. Build all three packages (bot_pkg, example, test)
colcon build

# 4. Source the built workspace overlay
source ~/ros2_basics_ws/install/setup.bash
```

> **Tip for beginners:** Run `source /opt/ros/lyrical/setup.bash` and `source ~/ros2_basics_ws/install/setup.bash` in **every new terminal** before running `ros2 run` or `ros2 launch`. For Gazebo/RViz GUI apps, also ensure `export DISPLAY=:0`.

---

## Step-by-Step Learning Path (`example` & `bot_pkg`)

### Step 1: Topics (Publishers & Subscribers)
Start with basic message passing in two separate terminals:

```bash
# Terminal 1
ros2 run example publisher_node

# Terminal 2
ros2 run example subscriber_node
```

More topic pairs to explore:
- **Industrial sensor demo (single launch)**: `ros2 launch example industrial_system.launch.py`
- **Individual pairs**:
  - `sensor_publisher` ↔ `sensor_subscriber` / `sensor_subsriber_warn`
  - `speed_publisher` ↔ `speed_subscriber`
  - `battery_publisher` ↔ `battery_subscriber`
  - `temp_publisher` ↔ `temp_subscriber`
  - `gps_publisher` ↔ `gps_subscriber`
  - `light_publisher` ↔ `light_subscriber`

Inspect live topics anytime:
```bash
ros2 topic list
ros2 topic echo /chatter
```

---

### Step 2: Services (Request / Response)
Run a service server and client in two terminals:

```bash
# Terminal 1
ros2 run example motor_server

# Terminal 2
ros2 run example motor_client
```

Or launch all service tutorials together:
```bash
ros2 launch example services.launch.py
```

Available service pairs:
- `service_server` / `service_client` and `server` / `client`
- `motor_server` / `motor_client` (`std_srvs/srv/SetBool`)
- `light_control_server` / `light_control_client` (`SetBool`)
- `emergency_stop_server` / `emergency_stop_client` (`SetBool`)
- `led_control_server` / `led_control_client`
- `battery_reset_server` / `battery_reset_client` (`std_srvs/srv/Trigger`)
- `calibrate_sensor_server` / `calibrate_sensor_client` (`Trigger`)

---

### Step 3: Custom Actions (`bot_pkg` + `example`)
`bot_pkg` defines six custom `.action` interfaces inside `src/bot_pkg/action/`:
- `Countdown.action`
- `NavigateToPoint.action`
- `Patrol.action`
- `PickAndPlace.action`
- `RotateRobot.action`
- `ScanArea.action`

Run an action server and client in two terminals:
```bash
# Terminal 1
ros2 run example countdown_action_server

# Terminal 2
ros2 run example countdown_action_client
```

Other action pairs:
- `navigate_action_server` / `navigate_action_client`
- `patrol_action_server` / `patrol_action_client`
- `pick_place_action_server` / `pick_place_action_client`
- `rotate_action_server` / `rotate_action_client`
- `scan_area_action_server` / `scan_area_action_client`
- `charge_battery_action_server` / `charge_battery_action_client`
- `fibonacci_action_server` / `fibonacci_action_client`

Or launch all action nodes together:
```bash
ros2 launch example actions.launch.py
```

---

### Step 4: Progressive URDF Modeling & RViz2 Visualization
The `src/example/urdf/` folder walks through URDF concepts step by step:

1. `01-myfirst.urdf` — Single link shape
2. `02-multipleshapes.urdf` — Multiple links and origins
3. `03-origins.urdf` — Joint coordinate transforms
4. `04-materials.urdf` — Colors and visual materials
5. `05-visual.urdf` — Rich visual geometries
6. `06-flexible.urdf` — Movable / continuous & revolute joints
7. `07-physics.urdf` — Mass, inertia, and collision tags
8. `four_wheel_car.urdf` & `three_wheel_bot.urdf` — Complete wheeled robot models

Visualize any URDF in RViz2 with interactive joint sliders ([demo_launch.py](src/example/launch/demo_launch.py)):
```bash
# Default (four_wheel_car.urdf + joint_state_publisher GUI)
ros2 launch example demo_launch.py

# Load any beginner URDF step by step
ros2 launch example demo_launch.py model:=$(ros2 pkg prefix example)/share/example/urdf/06-flexible.urdf

# Headless / custom joint_state_publisher node (no GUI)
ros2 launch example demo_launch.py gui:=false
```

---

### Step 5: Gazebo Sim, Teleop, Obstacle Avoidance & SLAM

#### A. Four-Wheel Car in Empty Gazebo World (`gazebo_car.launch.py`)
Launches Gazebo Sim, spawns `four_wheel_car.urdf`, and bridges `/cmd_vel`, `/odom`, `/tf`, and `/joint_states`:
```bash
# Terminal 1
ros2 launch example gazebo_car.launch.py

# Terminal 2 (drive with W/A/S/D, X to stop, Q to quit)
ros2 run example teleop_cmd_vel
```

#### B. Three-Wheel LiDAR Bot in `arena.sdf` (`gazebo_bot.launch.py`)
Launches Gazebo Sim with `src/example/worlds/arena.sdf`, spawns `three_wheel_bot.urdf` (equipped with 2D LiDAR on `/scan`), bridges ROS 2 topics, and opens RViz2 (`gazebo_bot.rviz`):
```bash
# Terminal 1
ros2 launch example gazebo_bot.launch.py

# Terminal 2 — choose either manual keyboard teleop OR autonomous obstacle avoidance:
ros2 run example teleop_cmd_vel
# OR
ros2 run example obstacle_avoider
```

#### C. Live 2D SLAM Mapping (`slam_mapping.launch.py`)
Starts `gazebo_bot.launch.py` (`three_wheel_bot` + `arena.sdf`) with `slam.rviz` and launches `slam_toolbox` (`online_async_launch.py` configured by `config/mapper_params_online_async.yaml`):
```bash
# Terminal 1
ros2 launch example slam_mapping.launch.py

# Terminal 2 (drive the robot around the arena to build /map)
ros2 run example teleop_cmd_vel
```

---

## Starter CMake Package (`test`)
`src/test/` provides a clean `ament_cmake` package boilerplate (`CMakeLists.txt`, `package.xml`, `include/test/`) plus minimal `src/publisher_node.py` and `src/subscriber_node.py` scripts publishing/subscribing on `/chatter` (`std_msgs/msg/String`). You can copy or extend it when creating new C++ or hybrid CMake packages.

---

## Troubleshooting Tips for New ROS 2 Developers

- **`Package 'example' not found` / `No executable found`**: Make sure you ran `colcon build` from the workspace root and sourced `install/setup.bash` in that terminal.
- **`bot_pkg` errors**: If you modify any `.action` file in `src/bot_pkg/action/`, rebuild with `colcon build --packages-select bot_pkg example` and re-source `install/setup.bash`.
- **Nodes can't see each other across terminals**: Check that every terminal shares the same `ROS_DOMAIN_ID` (for local single-machine practice, `export ROS_LOCALHOST_ONLY=1 ROS_DOMAIN_ID=42`).
- **Gazebo or RViz doesn't open over SSH/remote desktop**: Ensure `export DISPLAY=:0` is set in your terminal.
