## Robot and ROS and Vision Application

> [Wei Li Blog](https://2694048168.github.io/blog/)

### Quick Start

<details>
<summary> <span style="color:PeachPuff">Quick start to Install ROS2 and test the Develop Envs.</span> </summary>

- 安装 Linux Ubuntu发行版本, 配置shell(zsh)环境和SSH工具
```shell
# 更新 Ubuntu 的国内镜像源
# VM 虚拟机无法全屏问题
sudo apt install open-vm-tools-desktop
sudo reboot
```
- 执行 **ROS_Install.sh** 脚步安装 ROS2
- ROS2 安装环境验证测试
```shell
# 启动一个数据的发布者节点
ros2 run demo_nodes_cpp takler

# 启动一个数据的订阅者节点
ros2 run demo_nodes_py listener
```
- 海龟仿真实践
```shell
# 打开一个终端, 启动海龟仿真器
ros2 run turtlesim turtlesim_node

# 打开另一个终端, 启动键盘控制功能
ros2 run turtlesim turtle_teleop_key

# ROS2 命令
ros2 --help
# ROS2 运行节点程序,第一个参数表示功能包名称,第二个参数表示功能包内节点名称
ros2 run package_name node_name
# 查看当前运行 ROS2 系统中存在的节点
ros2 node list
# info 子命令查看节点的详细信息
ros2 node info /turtlesim
# 查看当前运行 ROS2 系统中存在的话题
ros2 topic list
# echo 子命令查看话题的消息数据
ros2 topic echo /turtle1/pose

# 发布话题信息
ros2 topic pub ......
# 发布服务请求
ros2 service call ......
# 发送动作目标
ros2 action send_goal ......

# ros2 rosbag 命令 数据录制和播放
ros2 bag record /turtle1/cmd_vel
ros2 bag play
```
</details>

### ROS2核心原理

<details>
<summary> <span style="color:PeachPuff">the Pipeline for ROS2 development and the Core Concepts for ROS2.</span> </summary>

- the Pipeline for ROS2 development
```shell
创建工作空间(Workspace) ---> 创建功能包 ---> 编写源代码(Cpp/Python) ---> 构建编译规则(CMakeLists.txt/setup.py) ---> 编译与调试(Compile & Debug) ---> 功能运行

# 依赖包安装方式请使用如下指令:
cd ~/dev_ws & rosdep install -i --from-path src --rosdistro jazzy -y
```

![image](image/workspace.png)

- Compile the Workspace
```shell
mkdir develop_workspace
cd develop_workspace
mkdir src
cd src
git clone https://gitee.com/guyuehome/ros2_21_tutorials.git

# or mkdir -p
mkdir -p ~/develop_workspace/src

# ROS2 提供 rosdep 命令自动安装 src 代码空间中各种功能包的依赖项
cd develop_workspace
rosdep install --from-paths src --ignore-src -r -y

# Install ROS2 compiler tool
sudo apt install python3-colcon-common-extensions

# 查看当前 ROS 的版本信息
echo $ROS_VERSION # 1 or 2
echo $ROS_DISTRO # jazzy or Humble or Foxy

cd develop_workspace/src/
colcon build
# 配置 workspace 的环境变量
echo "source ~/develop_workspace/install/setup.bash" >> ~/.bashrc
echo "source ~/develop_workspace/install/setup.zsh" >> ~/.zshrc

# create package for C++ or Python
ros2 pkg create --build-type ament_cmake learning_pkg_cpp
ros2 pkg create --build-type ament_python learning_pkg_python
colcon build

# 单独指定 功能包 进行编译构建
colcon build --packages-select learning_pkg_cpp # 不考虑依赖
colcon build --packages-up-to learning_pkg_python # 考虑相关依赖

# 清除 workspace 编译历史
rm install/ build/ log/ -rf
```

> 节点(Node)表示机器人执行特定任务或功能的**独立单元**, 节点之间通过 **消息传递和服务调用** 机制相互通信与协作, 共同实现机器人的复杂行为和智能决策.
- 每个节点都是一个进程
- 每个节点都是可以独立运行的可执行文件
- 每个节点都可以使用不同的编程语言
- 每个节点都可以分布式运行在不同主机中
- 每个节点需要一个唯一的名称
- the Pipeline for ROS2-Node develop
```shell
编程接口初始化(Init) ---> 创建节点并初始化 ---> 实现节点功能源代码(Cpp/Python) ---> 销毁节点并关闭接口

# 设置编译选项, 特别是 Python功能包(setup.py),
# 本质需要 colcon 编译构建工具需要知道如何构建为可执行文件
colcon build
ros2 run learning_pkg_cpp node_helloworld_class
ros2 run learning_pkg_python node_helloworld_class

# 在节点运行时, 可以查看节点的名称和信息
ros2 node list # 查看所有在运行的节点
ros2 node info /node_helloworld_class # 查看 节点 的详细信息

```

- 话题(Topic)、消息(Message)、发布者(Publisher)、订阅者(Subscriber)、异步
```shell
# 查看启动的话题列表
ros2 topic list

# 查看话题信息
ros2 topic info /chatter # 话题名

# 查看话题发布频率
ros2 topic hz /chatter

# 查看话题传输带宽
ros2 topic bw /chatter

# 查看话题数据
ros2 topic echo /chatter

# 发布话题消息, YAML 格式
ros2 topic pub /chatter std_msgs/msg/String "{data: 'Ithaca Message from Terminal'}"

```
- 服务(Service)、动作(Action)、同步
```shell
# 查看启动的服务列表
ros2 service list

# 列出服务及类型
ros2 service list -t

# 查看 服务数据类型
ros2 service type <service-name>
ros2 service type /add_two_ints

# 查看服务类型的详细结构
ros2 interface show <service_type>
ros2 interface show learning_interface/srv/AddTwoInts

# 确定服务数据（service-data）
# 使用花括号的字典格式
ros2 service call <name> <type> "{key1: value1, key2: value2}"
# 使用YAML格式
ros2 service call <name> <type> "key1: value1\nkey2: value2"

# 发送服务请求
ros2 service call <service-name> <service-type> <service-data>
ros2 service call /add_two_ints learning_interface/srv/AddTwoInts "{a: 12, b: 30}"
```

- 通信接口(Interface)-数据传递的标准接口
- 通信接口设计为与编程语言无关的方式, 类似Google-Protobuf序列化
- 话题(Topic)通信接口的定义使用 **.msg** 文件,由于单向传输,所以只需要描述传输的每帧数据
- 服务(Service)通信接口的定义使用 **.srv** 文件,包含请求(Request)和应答(Response)两个部分,通过中间的 **---** 区分
- 动作(Action)是另一种通信机制,用来描述机器人的一个运动过程,使用 **.action** 文件定位, 包含目标(Goal)、结果(Result)和反馈(Feedback)三个部分,通过 **---** 区分
- ROS安装路径中 **share** 文件夹中涵盖了标准的通信接口的定义

![image](image/Interface.png)

```shell
# 查看 ROS2 系统中所有 通信接口 列表
ros2 interface list

# 查看 通信接口的详细定义
ros2 interface show <interface-name>
ros2 interface show action_msgs/msg/GoalInfo

# 查看 功能包中的通信接口定义
ros2 interface package <package-name>
ros2 interface package learning_interface
```

- 动作(Action)-完成行为的流程管理
    - 在下达执行某一动作的命令后, 机器人周期性的反馈当前动作的实时进度, 并最终执行结果的通信机制
    - 动作(Action)提供了一个**精度条**,随时把控进度
    - 动作的通信模型：基于客户端/服务端的 C/S 模型

![image](image/Action.png)

- 动作(Action)过程中的数据通信接口使用 **.action** 文件定义
- 动作(Action)也是一种同步机制, 不断反馈
- 一对多通信, 动作中客户端可以有多个,都可以发送动作命令,但是服务端只有一个(机器人),执行完一个动作在执行下一个动作
- 动作 = 两个服务 + 一个话题 : Action是一种应用层的通信机制,其底层是基于话题和服务实现的

> 在动作通信过程中,客户端发送动作的目标(Goal)——发布请求让机器人执行某动作; 服务端执行该动作——控制机器人完成动作,同时周期性反馈动作执行过程中状态. 如果是一个导航动作,则可以周期性反馈机器人的坐标; 如果是机械臂抓取动作,则可以周期性反馈机械臂的实时姿态. 动作执行完毕后, 服务端再反馈一个动作结束的信息,整个通信过程结束.

```shell
# 查看正在运行时的动作服务列表
ros2 action list

# 查看服务数据类型
ros2 action info <action_name>
ros2 action info /move_circle

# 查看动作定义
ros2 interface show learning_interface/action/MoveCircle

# 发送服务请求
ros2 action send_goal <action_name> <action_type> <action_data>
ros2 action send_goal /move_circle learning_interface/action/MoveCircle "{enable: true}"
```

- 参数(Parameter): 机器人系统的全局字典, 类似 C++ 全局变量
- 参数(Parameter)通信模型, ROS2提供动态配置机制,通过回调函数范式动态同步参数

![image](image/Parameter.png)

```shell
# 查看参数列表
ros2 param list

# 参数查询和修改
ros2 param describe turtlesim background_b # 查看参数的描述信息
ros2 param get turtlesim background_b # 查询参数
ros2 param set turtlesim background_b 10 # 修改参数

# 参数文件保存和加载 YAML 格式
ros2 param dump turtlesim >> turtlesim.yaml # 将节点参数保存到文件
ros2 param load turtlesim turtlesim.yaml # 加载文件的所有参数
```

- 数据分发服务(DDS): 机器人系统的神经网络, 模块间高速和频繁的交换数据通讯
- DDS(Data Distribution Service),实时系统设计的数据分发/订阅标准
- DDS标准的实现很多, 主要是效率差异; DDS 通信模型:
    - 点对点模式
    - Broker模式
    - 广播模式
    - 数据为中心模式(DDS)

![image](image/DDS.png)

- DDS & ROS2 结合:
    - DDS Domain概念, 处于同一Domain才能相互通信,避免无用数据占用资源
    - DDS 质量服务(QoS)策略, 网络传输策略, 应用程序指定需要的网络传输质量,数据提供者和接受者间的合约
        - **DEADLINE** ： 表示节点间必须在每个截止时间内完成一次通信
        - **HISTORY** ：表示针对历史数据的缓存大小
        - **RELIABILITY** ： BEST_EFFORT(尽力传输模式) || RELIABLE(可信赖模式)
        - **DURABILITY** ： 配置为针对晚加入节点, 保证有一定历史数据发送过去
- QoS 在ROS2中通过结构体配置: **/opt/ros/jazzy/include/rmw/rmw/types.h** 
- QoS 在ROS2中默认参数配置: **/opt/ros/jazzy/include/rmw/rmw/qos_profiles.h** 
- DDS稳定安全,但是针对大量数据传输效率低 ---> Zenoh 通信机制
- 发布者和订阅者的 QoS 策略不同时, 无法进行相互通信
```shell
ros2 topic pub /chatter std_msgs/msg/String "{data: 'Ithaca message from terminal'}" --qos-reliability best_effort
ros2 topic echo /chatter --qos-reliability reliable
ros2 topic echo /chatter --qos-reliability best_effort

# ROS2 查看话题的QoS策略
ros2 topic info /chatter --verbose
```

- ROS2 提供可以在多计算平台上任务分配的范式:分布式通信
- ROS2 通过设置 DOMAIN ID 划分网络分组

</details>


### ROS2 常用工具

<details>
<summary> <span style="color:PeachPuff">ROS2常用工具,让机器人开发更加便捷</span> </summary>

- 机器人系统开发设计：开发代码、节点管理、数据可视化、场景仿真
- Launch：多节点启动与配置脚本
    - Launch 本质是 Python脚本文件,核心目的是启动节点,可以配置在命令行中输入各种参数
```shell
ros2 launch learning_launch simple.launch.py
```
- 重映射机制,ROS提高代码复用性,直接修改通信接口的名称(复用已有功能,不需要该代码)
- Launch文件支持嵌套,类型 C++ 中 include 概念和 namespace 概念
- 工业机器人坐标系：
    - 机器人安装的位置, 基坐标系(Base Frame)
    - 机器人安装位置在外部环境下的参考系, 世界坐标系(World Frame)
    - 机器人末端夹爪的位置, 工具坐标系(Tool Frame)
    - 外部被操作物体的位置, 目标坐标系(Object Frame)
- 坐标系的变换: 平移和旋转 ---> 矩形描述
- ROS2 中的 tf 工具：针对坐标系进行管理,通过广播机制实时更新整个坐标结构树的变化
```shell
# 查看当前存在坐标系, tf小工具
# 默认当前终端路径下生成 frames.pdf 文件
ros2 run tf2_tools view_frames

# 查看两个坐标系间的具体关系
ros2 run tf2_ros tf2_echo turtle2 turtle1

# 坐标可视化(RViz) rviz2
```
- 静态tf变换：两者间相对位置不改变
- 动态tf变换：两者间相对位姿会发生变换的坐标系关系, 动态tf广播维护
- 如何查询两个坐标系间的位置关系, tf坐标监听



</details>