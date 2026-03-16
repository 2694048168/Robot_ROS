#!/usr/bin/env python3
# -*- coding: utf-8 -*-

'''
@File: service_object_server.py
@Python Version: 3.12.1
@Author: Wei Li (Ithaca)
@Email: weili_yzzcq@163.com
@Blog: https://2694048168.github.io/blog/
@Date: 2026-02-06
@copyright Copyright (c) 2026 Wei Li
@Description: ROS2 节点 服务的 服务端
'''


import time

import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer # ROS2 动作服务类
from learning_interface.action import MoveCircle # 自定义的圆周运动接口


class MoveCircleActionServer(Node):
    def __init__(self, name):
        # ROS2节点父类初始化
        super().__init__(name)                                          

        # 创建动作服务端(接口类型, 动作名, 回调函数)
        self._action_server = ActionServer(self, MoveCircle, "move_circle", self.execute_callback)

    # 执行收到动作目标后的处理函数
    def execute_callback(self, goal_handle):
        self.get_logger().info("Moving circle......")
        # 创建一个动作反馈信息的消息
        feedback_msg = MoveCircle.Feedback()

        # 从 0° 到 360°, 执行圆周运动,并周期性反馈信息
        for i in range(0, 360, 30):
            # 创建反馈信息, 表示当前执行的角度
            feedback_msg.state = i
            self.get_logger().info(f"Publishing feedback: {feedback_msg.state}")
            # 发布反馈信息
            goal_handle.publish_feedback(feedback_msg)
            time.sleep(0.5)
        
        # 动作执行成功
        goal_handle.succeed()
        # 创建结果消息
        result = MoveCircle.Result()
        result.finish = True
        return result


def main(args=None):
    rclpy.init(args=args)

    # 创建ROS2节点对象并进行初始化
    node = MoveCircleActionServer("action_move_server")  

    # 循环等待ROS2退出
    rclpy.spin(node)                                 

    node.destroy_node()
    rclpy.shutdown()
