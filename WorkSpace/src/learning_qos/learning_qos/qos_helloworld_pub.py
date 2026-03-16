#!/usr/bin/env python3
# -*- coding: utf-8 -*-

'''
@File: qos_helloworld_pub.py
@Python Version: 3.12.1
@Author: Wei Li (Ithaca)
@Email: weili_yzzcq@163.com
@Blog: https://2694048168.github.io/blog/
@Date: 2026-02-09
@copyright Copyright (c) 2026 Wei Li
@Description: ROS2 节点 以固定 QoS 发布话题
'''

import rclpy                        
from rclpy.node import Node
from std_msgs.msg import String
from rclpy.qos import QoSProfile, QoSReliabilityPolicy, QoSHistoryPolicy  # ROS2 QoS类


class PublisherNode(Node):
    def __init__(self, name):
        super().__init__(name)                                    
        
        # 创建一个QoS原则
        qos_profile = QoSProfile(                                 
            # reliability=QoSReliabilityPolicy.BEST_EFFORT,
            reliability=QoSReliabilityPolicy.RELIABLE,
            history=QoSHistoryPolicy.KEEP_LAST,
            depth=1
        )

        self.index = 1

        # 创建发布者对象（消息类型、话题名、QoS原则）
        self.pub = self.create_publisher(String, "chatter", qos_profile)   
        self.timer = self.create_timer(0.5, self.timer_callback)
        
    def timer_callback(self):                                
        msg = String()
        self.index += 1                           
        msg.data = f'Hello World {self.index}'                             
        self.pub.publish(msg)                                
        self.get_logger().info('Publishing: "%s"' % msg.data)         
        

def main(args=None):
    rclpy.init(args=args)

    # 创建ROS2节点对象并进行初始化
    node = PublisherNode("qos_helloworld_pub")    
    # 循环等待ROS2退出
    rclpy.spin(node)                                 

    node.destroy_node()
    rclpy.shutdown()
