# 🤖 Autonomous Semantic Mapping using ROS2

An autonomous mobile robotics project built using **ROS2 Humble**, **Gazebo**, **Navigation2**, **SLAM Toolbox**, and **AprilTag detection**.

This project demonstrates an autonomous mobile robot capable of exploring an unknown indoor environment, constructing a real-time occupancy map using SLAM Toolbox, detecting AprilTag-based landmarks, and building a semantic representation of the environment. The system integrates perception, mapping, localization, and autonomous navigation into a complete ROS2 pipeline.

---

# 📌 Features

- Autonomous exploration of an unknown environment
- Real-time occupancy grid mapping using SLAM Toolbox
- Autonomous navigation using Navigation2
- AprilTag detection using `pupil_apriltags`
- Semantic landmark database
- Multiple AprilTag support
- TurtleBot3 simulation in Gazebo
- Live camera visualization
- ROS2 topic-based modular architecture

---

# 📊 Key Capabilities

- Frontier-based autonomous exploration
- Simultaneous Localization and Mapping (SLAM)
- AprilTag-based semantic landmark detection
- Multi-tag recognition and storage
- Modular ROS2 node architecture
- Autonomous navigation in simulation
- Integration of perception and mapping

---

# 🎯 Why Semantic Mapping?

Traditional SLAM produces only a **geometric map**, representing occupied and free space.

This project extends that concept by introducing **semantic landmarks** using AprilTags. Every detected tag is stored only once along with its associated location, allowing the robot to recognize meaningful locations instead of relying solely on geometric information.

This semantic layer can later be used for tasks such as:

- Autonomous navigation to specific landmarks
- Object delivery
- Inspection missions
- Human-robot interaction
- Long-term environment understanding

---

# 🛠 Technologies Used

| Technology | Purpose |
|------------|---------|
| ROS2 Humble | Robotics middleware |
| Gazebo | Robot simulation |
| Navigation2 | Autonomous navigation |
| SLAM Toolbox | Real-time mapping |
| TurtleBot3 | Mobile robot platform |
| OpenCV | Image processing |
| pupil_apriltags | AprilTag detection |
| RViz2 | Visualization |
| Python | ROS2 node development |

---

# 🏗 System Architecture

```text
                Gazebo Simulation
                        │
                        ▼
            TurtleBot3 + Camera + LiDAR
              │                    │
              ▼                    ▼
       SLAM Toolbox         AprilTag Detection
              │                    │
              ▼                    ▼
      Occupancy Grid      Semantic Landmark Database
              │                    │
              └──────────┬─────────┘
                         ▼
                   Navigation2
                         │
                         ▼
             Autonomous Exploration
```

---

# 🚀 Project Workflow

1. Launch TurtleBot3 in Gazebo.
2. Start SLAM Toolbox to generate an occupancy map.
3. Launch Navigation2.
4. Begin autonomous frontier exploration.
5. Detect AprilTags using the onboard camera.
6. Store every unique tag in a semantic landmark database.
7. Continue exploration until the environment has been mapped.

---

# 📂 Repository Structure

```text
Autonomous-Semantic-Mapping
│
├── target_robot_ws
│   ├── src
│   │   └── target_tracker
│   ├── package.xml
│   ├── setup.py
│   └── launch
│
├── images
│
├── README.md
│
└── LICENSE
```

---

# ▶️ Running the Project

## Terminal 1 – Gazebo

```bash
source /opt/ros/humble/setup.bash

export TURTLEBOT3_MODEL=burger_cam

ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
```

---

## Terminal 2 – SLAM Toolbox

```bash
source /opt/ros/humble/setup.bash

ros2 launch slam_toolbox online_async_launch.py
```

---

## Terminal 3 – Navigation2

```bash
source /opt/ros/humble/setup.bash

export TURTLEBOT3_MODEL=burger_cam

ros2 launch turtlebot3_navigation2 navigation2.launch.py use_sim_time:=True slam:=True
```

---

## Terminal 4 – Frontier Exploration

```bash
source /opt/ros/humble/setup.bash

source ~/exploration_ws/install/setup.bash

ros2 launch explore_lite explore.launch.py
```

---

## Terminal 5 – AprilTag Vision Node

```bash
source /opt/ros/humble/setup.bash

source ~/target_robot_ws/install/setup.bash

ros2 run target_tracker vision_node
```

---

# 📷 Results

The autonomous system successfully:

- Explores an unknown environment without manual intervention.
- Generates a real-time occupancy map using SLAM.
- Detects multiple AprilTags.
- Maintains a semantic landmark database.
- Integrates perception with autonomous navigation.
- Demonstrates a complete ROS2 perception and navigation pipeline.

---

# 📸 Project Screenshots

Add screenshots inside an `images/` folder.

Example:

```text
images/
├── gazebo.png
├── rviz.png
├── apriltag_detection.png
└── semantic_map.png
```

Then include them like this:

```markdown
## Gazebo Simulation

![Gazebo](images/gazebo.png)

## SLAM Map

![RViz](images/rviz.png)

## AprilTag Detection

![AprilTag](images/apriltag_detection.png)

## Semantic Mapping

![Semantic Map](images/semantic_map.png)
```

---

# 🎥 Demo Video

A complete demonstration of the project can be found here:

**Demo:** *(Add your LinkedIn or YouTube video link here after recording.)*

---

# 🔮 Future Work

- Estimate true world coordinates of AprilTags
- RViz semantic landmark visualization
- Mission Manager for navigation to selected landmarks
- Navigation to stored semantic landmarks
- Multi-robot semantic mapping
- Deployment on a physical TurtleBot3 platform

---

# 👩‍💻 Author

**Varshini Rao**

B.Tech – Robotics and Automation

JSS Academy of Technical Education, Bengaluru

---

# 🙏 Acknowledgements

This project makes use of the following open-source robotics frameworks and libraries:

- ROS2
- Open Robotics
- TurtleBot3
- Navigation2
- SLAM Toolbox
- OpenCV
- AprilTag Library (`pupil_apriltags`)

---

# ⭐ If you found this project interesting, please consider giving it a star!
