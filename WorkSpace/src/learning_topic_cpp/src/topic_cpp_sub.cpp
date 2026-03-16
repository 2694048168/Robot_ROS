/**
 * @file topic_cpp_sub.cpp
 * @author Wei Li (Ithaca) (weili_yzzca@163.com)
 * @brief 
 * @version 0.1
 * @date 2026-01-31
 * 
 * @copyright Copyright (c) 2026
 * 
 */

#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/string.hpp" // 字符串消息类型

#include <string>
#include <chrono>
#include <functional>
#include <memory>

class SubscriberNode : public rclcpp::Node
{
public:
    SubscriberNode()
    :Node("topic_cpp_sub") // 初始化父节点
    {
        // 创建订阅者对象(消息类型,话题名,订阅者回调函数,队列长度)
        mpSubscription = this->create_subscription<std_msgs::msg::String>(       
                "chatter", 10, std::bind(&SubscriberNode::topic_callback, this, std::placeholders::_1));
    }

private:
// 创建回调函数，执行收到话题消息后对数据的处理
    void topic_callback(const std_msgs::msg::String::SharedPtr msg) const
    {
        // 输出日志信息，提示订阅收到的话题消息
        RCLCPP_INFO(this->get_logger(), "I heard: '%s'", msg->data.c_str());       
    }

private:
    rclcpp::Subscription<std_msgs::msg::String>::SharedPtr mpSubscription;
};

// ------------------------------------
int main(int argc, const char** argv)
{
    // 初始化 ROS2 C++ 接口
    rclcpp::init(argc, argv);

    // 创建 ROS2 节点对象并初始化
    rclcpp::spin(std::make_shared<SubscriberNode>());

    // 关闭 ROS2 C++ 接口
    rclcpp::shutdown();

    return 0;
}
