/**
 * @file topic_cpp_pub.cpp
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

class PublisherNode : public rclcpp::Node
{
public:
    PublisherNode()
    :Node("topic_cpp_pub") // 初始化父节点
    {
        // 创建发布者对象(消息类型,话题名,队列长度)
        mpPublisher = this->create_publisher<std_msgs::msg::String>("chatter", 10);
        
        // 创建定时器, 周期性执行回调函数
        using namespace std::chrono_literals;
        mpTimer = this->create_wall_timer(500ms, std::bind(&PublisherNode::timer_callback, this));
    }

private:
    void timer_callback()
    {
        auto msg = std_msgs::msg::String();
        msg.data = std::to_string(++mIdx) + " Hello ROS2 world";
        mpPublisher->publish(msg);
        RCLCPP_INFO(this->get_logger(), "Pushlishing: '%s'", msg.data.c_str());
    }

private:
    rclcpp::TimerBase::SharedPtr mpTimer;
    size_t mIdx = 0;
    rclcpp::Publisher<std_msgs::msg::String>::SharedPtr mpPublisher;
};

// ------------------------------------
int main(int argc, const char** argv)
{
    // 初始化 ROS2 C++ 接口
    rclcpp::init(argc, argv);

    // 创建 ROS2 节点对象并初始化
    rclcpp::spin(std::make_shared<PublisherNode>());

    // 关闭 ROS2 C++ 接口
    rclcpp::shutdown();

    return 0;
}
