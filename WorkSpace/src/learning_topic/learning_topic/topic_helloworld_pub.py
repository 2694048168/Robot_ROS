#!/usr/bin/env python3
# -*- coding: utf-8 -*-

'''
@File: topic_helloworld_pub.py
@Python Version: 3.12.1
@Author: Wei Li (Ithaca)
@Email: weili_yzzcq@163.com
@Blog: https://2694048168.github.io/blog/
@Date: 2026-01-30
@copyright Copyright (c) 2026 Wei Li
@Description: ROS2 节点 实现 发布话题
'''

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class PublisherNode(Node):
    def __init__(self, name):
        super().__init__(name)

        # create 发布者对象(消息类型，话题名，队列长度)
        self.pub = self.create_publisher(String, "chatter", 10)

        # create 定时器 unit:s, 周期定时执行回调函数
        self.timer = self.create_timer(0.5, self.timer_callback)

    # 回调函数
    def timer_callback(self):
        msg = String() # String类型的消息对象
        msg.data = "Hello ROS2 World"
        self.pub.publish(msg)
        self.get_logger().info(f"Publishing: {msg.data}")
        

def main(args=None):
    rclpy.init(args=args)

    node = PublisherNode("topic_helloworld_pub")
    rclpy.spin(node)
    node.destroy_node()

    rclpy.shutdown()
