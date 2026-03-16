cmake_minimum_required(VERSION 3.20)
project(learning_pkg_cpp)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# find dependencies
find_package(ament_cmake REQUIRED)
# uncomment the following section in order to fill in
# further dependencies manually.
# find_package(<dependency> REQUIRED)

# 查找依赖的功能包 rclcpp, 提供 ROS2 C++基础接口
find_package(rclcpp REQUIRED)

set(TargetName "node_helloworld_class")
add_executable(${TargetName} src/node_helloworld_class.cpp)
# 编译可执行文件时 连接 rclcpp 依赖库
ament_target_dependencies(${TargetName} rclcpp)

# 将生成的可执行文件拷贝到 install 的 lib 文件夹 
install(TARGETS
    ${TargetName}
    DESTINATION lib/${PROJECT_NAME}
)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  # the following line skips the linter which checks for copyrights
  # comment the line when a copyright and license is added to all source files
  set(ament_cmake_copyright_FOUND TRUE)
  # the following line skips cpplint (only works in a git repo)
  # comment the line when this package is in a git repo and when
  # a copyright and license is added to all source files
  set(ament_cmake_cpplint_FOUND TRUE)
  ament_lint_auto_find_test_dependencies()
endif()

ament_package()
