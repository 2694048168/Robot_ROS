/**
 * @file node_helloworld_class.cpp
 * @author Wei Li (Ithaca) (weili_yzzca@163.com)
 * @brief 
 * @version 0.1
 * @date 2026-01-29
 * 
 * @copyright Copyright (c) 2026
 * 
 */

#include "rclcpp/rclcpp.hpp" 

class HelloWroldNode : public rclcpp::Node
{
public:
    HelloWroldNode()
    :Node("node_helloworld_class") // 初始化父节点
    {
        while(rclcpp::ok())
        {
            RCLCPP_INFO(this->get_logger(), "Hello ROS2 World");
            sleep(1);
        }

    }

};

// ------------------------------------
int main(int argc, const char** argv)
{
    // 初始化 ROS2 C++ 接口
    rclcpp::init(argc, argv);

    // 创建 ROS2 节点对象并初始化
    rclcpp::spin(std::make_shared<HelloWroldNode>());

    // 关闭 ROS2 C++ 接口
    rclcpp::shutdown();

    return 0;
}