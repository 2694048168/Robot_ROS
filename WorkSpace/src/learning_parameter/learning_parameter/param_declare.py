#!/usr/bin/env python3
# -*- coding: utf-8 -*-

'''
@File: param_declare.py
@Python Version: 3.12.1
@Author: Wei Li (Ithaca)
@Email: weili_yzzcq@163.com
@Blog: https://2694048168.github.io/blog/
@Date: 2026-02-08
@copyright Copyright (c) 2026 Wei Li
@Description: ROS2 全局参数字典
'''

import rclpy                        
from rclpy.node import Node


class ParameterNode(Node):
    def __init__(self, name):
        super().__init__(name)

        # 定时器 2s 周期性执行回调函数
        self.timer = self.create_timer(2, self.timer_callback)
        
        self.index = 1

        # 创建参数, 并设置参数默认值
        self.declare_parameter("robot_name", "my_Robot")

    # 创建回调函数
    def timer_callback(self):                                           
        # 从ROS2系统中读取参数的值
        robot_name_param = self.get_parameter('robot_name').get_parameter_value().string_value   

        # 输出日志信息，打印读取到的参数值
        self.get_logger().info('Hello %s!' % robot_name_param)     
        
        if(self.index % 2 == 0):
            # 重新将参数值设置为指定值
            new_name_param = rclpy.parameter.Parameter('robot_name',   
                                rclpy.Parameter.Type.STRING, 'mbot')

            all_new_parameters = [new_name_param]
            # 将重新创建的参数列表发送给ROS2系统
            self.set_parameters(all_new_parameters)
        else:
            # 重新将参数值设置为指定值
            new_name_param = rclpy.parameter.Parameter('robot_name',   
                                rclpy.Parameter.Type.STRING, 'my_Robot')

            all_new_parameters = [new_name_param]
            # 将重新创建的参数列表发送给ROS2系统
            self.set_parameters(all_new_parameters)
        self.index += 1


def main(args=None):
    rclpy.init(args=args)

    node = ParameterNode("param_declare")
    # 循环等待ROS2退出
    rclpy.spin(node)                           

    node.destroy_node()
    rclpy.shutdown()
