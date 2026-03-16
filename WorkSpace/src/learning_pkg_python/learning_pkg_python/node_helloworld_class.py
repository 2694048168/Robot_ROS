#!/usr/bin/env python3
# -*- coding: utf-8 -*-

'''
@File: node_helloworld_class.py
@Python Version: 3.12.1
@Author: Wei Li (Ithaca)
@Email: weili_yzzcq@163.com
@Blog: https://2694048168.github.io/blog/
@Date: 2026-01-17
@copyright Copyright (c) 2026 Wei Li
@Description: ROS2 节点
'''

import rclpy # ROS2 python 接口库
from rclpy.node import Node # ROS2 节点类
import time


class HelloWorldNode(Node):
    def __init__(self, node_name):
        super().__init__(node_name)
        while rclpy.ok(): # ROS2 是否正常运行
            self.get_logger().info("Hello ROS2 World") # ROS2 日志
            time.sleep(0.5)


def main(args=None):
    rclpy.init(args=args) # 初始化 ROS2
    node = HelloWorldNode("node_helloworld_class")
    rclpy.spin(node) # 循环等待 ROS2 退出
    node.destroy_node()
    rclpy.shutdown() # 关闭 ROS2
