/**
 * @file service_adder_client.cpp
 * @author Wei Li (Ithaca) (weili_yzzca@163.com)
 * @brief 
 * @version 0.1
 * @date 2026-02-02
 * 
 * @copyright Copyright (c) 2026
 * 
 */

#include "learning_interface/srv/add_two_ints.hpp" // 自定义服务接口
#include "rclcpp/rclcpp.hpp"

#include <chrono>
#include <memory>

// ------------------------------------
int main(int argc, const char **argv)
{
    // 初始化 ROS2 C++ 接口
    rclcpp::init(argc, argv);

    if (3 != argc)
    {
        RCLCPP_INFO(rclcpp::get_logger("rclcpp"), "Usage: service_adder_client X Y");
        return 1;
    }

    // 创建 ROS2 节点对象并初始化
    auto pNode = rclcpp::Node::make_shared("service_adder_client");

    // 创建客户端对象(服务接口类型, 服务名)
    auto pClient = pNode->create_client<learning_interface::srv::AddTwoInts>("add_two_ints");

    // 创建服务接口数据
    auto pRequeset = std::make_shared<learning_interface::srv::AddTwoInts::Request>();
    pRequeset->a   = atoll(argv[1]);
    pRequeset->b   = atoll(argv[2]);

    // 循环等待服务端成功启动
    using namespace std::chrono_literals;
    while (!pClient->wait_for_service(1s))
    {
        if (!rclcpp::ok())
        {
            RCLCPP_INFO(rclcpp::get_logger("rclcpp"), "Interrupted while waiting for the service. Exiting.");
            return 0;
        }

        RCLCPP_INFO(rclcpp::get_logger("rclcpp"), "service not available, waiting again...");
    }

    // 异步方式发送服务请求
    auto result = pClient->async_send_request(pRequeset);

    // 接收服务器端的反馈数据
    if (rclcpp::spin_until_future_complete(pNode, result) == rclcpp::FutureReturnCode::SUCCESS)
    {
        // 将收到的反馈信息打印输出
        RCLCPP_INFO(rclcpp::get_logger("rclcpp"), "Sum: %ld", result.get()->sum);
    }
    else
    {
        RCLCPP_ERROR(rclcpp::get_logger("rclcpp"), "Failed to call service add_two_ints");
    }

    // 关闭 ROS2 C++ 接口
    rclcpp::shutdown();

    return 0;
}
