/**
 * @file param_declare.cpp
 * @author Wei Li (Ithaca) (weili_yzzca@163.com)
 * @brief 
 * @version 0.1
 * @date 2026-02-08
 * 
 * @copyright Copyright (c) 2026
 * 
 */

#include "rclcpp/rclcpp.hpp"

#include <chrono>
#include <functional>
#include <string>

class ParameterNode : public rclcpp::Node
{
public:
    ParameterNode()
        : Node("param_declare")
    {
        this->declare_parameter("robot_name", "mbot");

        // 创建一个定时器，定时执行回调函数
        using namespace std::chrono_literals;
        mTtimer = this->create_wall_timer(1000ms, std::bind(&ParameterNode::timer_callback, this));
    }

    // 创建定时器周期执行的回调函数
    void timer_callback()
    {
        // 从ROS2系统中读取参数的值
        std::string robot_name_param = this->get_parameter("robot_name").as_string();

        // 输出日志信息，打印读取到的参数值
        RCLCPP_INFO(this->get_logger(), "Hello %s!", robot_name_param.c_str());

        if (mIndex % 2 == 0)
        {
            // 重新将参数值设置为指定值
            std::vector<rclcpp::Parameter> all_new_parameters{rclcpp::Parameter("robot_name", "mbot")};

            // 将重新创建的参数列表发送给ROS2系统
            this->set_parameters(all_new_parameters);
        }
        else
        {
            // 重新将参数值设置为指定值
            std::vector<rclcpp::Parameter> all_new_parameters{rclcpp::Parameter("robot_name", "My_Robot")};

            // 将重新创建的参数列表发送给ROS2系统
            this->set_parameters(all_new_parameters);
        }
        ++mIndex;
    }

private:
    rclcpp::TimerBase::SharedPtr mTtimer;

    int mIndex = 0;
};

// ------------------------------------
int main(int argc, const char **argv)
{
    // 初始化 ROS2 C++ 接口
    rclcpp::init(argc, argv);

    // 循环等待ROS2退出
    rclcpp::spin(std::make_shared<ParameterNode>());

    // 关闭 ROS2 C++ 接口
    rclcpp::shutdown();

    return 0;
}
