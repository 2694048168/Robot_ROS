#!/usr/bin/env python3
# -*- coding: utf-8 -*-

'''
@File: interface_object_sub.py
@Python Version: 3.12.1
@Author: Wei Li (Ithaca)
@Email: weili_yzzcq@163.com
@Blog: https://2694048168.github.io/blog/
@Date: 2026-02-05
@copyright Copyright (c) 2026 Wei Li
@Description: ROS2 节点 实现 订阅话题
'''

import rclpy                                      
from rclpy.node import Node                       
from std_msgs.msg import String                    # 字符串消息类型
from learning_interface.msg import ObjectPosition  # 自定义的目标位置消息


class SubscriberNode(Node):
    def __init__(self, name):
        # ROS2节点父类初始化
        super().__init__(name)   
        # 创建订阅者对象（消息类型、话题名、订阅者回调函数、队列长度                                                 
        self.sub = self.create_subscription(\
            ObjectPosition, "/object_position", self.listener_callback, 10)       

    # 创建回调函数，执行收到话题消息后对数据的处理
    def listener_callback(self, msg):                                             
        # 输出日志信息，提示订阅收到的话题消息
        self.get_logger().info('Target Position: "(%d, %d)"' % (msg.x, msg.y))                                 
        

def main(args=None):
    rclpy.init(args=args)

    # 创建ROS2节点对象并进行初始化
    node = SubscriberNode("interface_object_sub")
    rclpy.spin(node)
    node.destroy_node()

    rclpy.shutdown()
