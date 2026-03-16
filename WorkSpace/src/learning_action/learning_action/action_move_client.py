#!/usr/bin/env python3
# -*- coding: utf-8 -*-

'''
@File: service_object_cilent.py
@Python Version: 3.12.1
@Author: Wei Li (Ithaca)
@Email: weili_yzzcq@163.com
@Blog: https://2694048168.github.io/blog/
@Date: 2026-02-06
@copyright Copyright (c) 2026 Wei Li
@Description: ROS2 节点 服务的 客户端
'''


import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient # ROS2 动作客户端类
from learning_interface.action import MoveCircle # 自定义的圆周运动接口


class MoveCircleActionClient(Node):
    def __init__(self, name):
        # ROS2节点父类初始化
        super().__init__(name)                                          

        # 创建动作服务端(接口类型, 动作名)
        self._action_client = ActionClient(self, MoveCircle, "move_circle")

    # 创建发送动作目标的函数
    def send_goal(self, enable):
        self.get_logger().info("Moving circle......")
        # 创建一个动作目标的消息
        goal_msg = MoveCircle.Goal()
        # 设置动作目标为使能, 希望机器人开始运动
        goal_msg.enable = True

        # 等待动作的服务端启动
        self._action_client.wait_for_server()
        # 异步方式发送动作的目标
        self._send_goal_future = self._action_client.send_goal_async(
            goal_msg, #动作目标
            feedback_callback=self.feedback_callback #处理周期性反馈消息的回调函数
        )

        # 设置一个服务端收到目标后反馈的回调函数
        self._send_goal_future.add_done_callback(self.goal_response_callback)

    # 创建服务端收到目标后反馈信息的回调函数
    def goal_response_callback(self, future):
        # 接受动作的结果
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().info(f"Goal rejected")
            return

        # 动作顺利执行
        self.get_logger().info("Goal accepted")
        # 异步获取动作的最终执行结果反馈
        self._get_result_future = goal_handle.get_result_async()
        # 设置收到最终结果的回调函数
        self._get_result_future.add_done_callback(self.get_result_callback)

    # 创建收到最终结果的回调函数
    def get_result_callback(self, future):
        # 读取动作执行的结果
        result = future.result().result
        self.get_logger().info(f"Result {result.finish}")

    # 创建处理周期性反馈消息的回调函数
    def feedback_callback(self, feedback_msg):
        # 读取反馈的数据
        feedback = feedback_msg.feedback
        self.get_logger().info(f"Received feedback {feedback.state}")


def main(args=None):
    rclpy.init(args=args)

    # 创建ROS2节点对象并进行初始化
    node = MoveCircleActionClient("action_move_cilent")  
    # 发送动作目标
    node.send_goal(True)

    # 循环等待ROS2退出
    rclpy.spin(node)                                 

    node.destroy_node()
    rclpy.shutdown()
