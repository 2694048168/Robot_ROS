#!/usr/bin/env python3
# -*- coding: utf-8 -*-

'''
@File: topic_helloworld_sub.py
@Python Version: 3.12.1
@Author: Wei Li (Ithaca)
@Email: weili_yzzcq@163.com
@Blog: https://2694048168.github.io/blog/
@Date: 2026-01-30
@copyright Copyright (c) 2026 Wei Li
@Description: ROS2 节点 实现 话题的订阅
'''

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class SubscriberNode(Node):
    def __init__(self, name):
        super().__init__(name)

        # create 订阅者对象(消息类型，话题名，订阅者回调函数, 队列长度)
        self.pub = self.create_subscription(String, "chatter", self.listener_callback,10)

    # 回调函数
    def listener_callback(self, msg):
        # ROS2后台存在一个轮询机制(异步),当有数据进入消息,触发回调函数
        self.get_logger().info(f"Publishing: {msg.data}")


def main(args=None):
    rclpy.init(args=args)

    node = SubscriberNode("topic_helloworld_sub")
    rclpy.spin(node)
    node.destroy_node()

    rclpy.shutdown()
