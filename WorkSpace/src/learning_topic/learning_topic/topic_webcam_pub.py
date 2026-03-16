#!/usr/bin/env python3
# -*- coding: utf-8 -*-

'''
@File: topic_webcam_pub.py
@Python Version: 3.12.1
@Author: Wei Li (Ithaca)
@Email: weili_yzzcq@163.com
@Blog: https://2694048168.github.io/blog/
@Date: 2026-02-01
@copyright Copyright (c) 2026 Wei Li
@Description: ROS2 节点 实现 相机驱动采集图像后发布话题
'''

import rclpy                        
from rclpy.node import Node         
from sensor_msgs.msg import Image   # 图像消息类型
from cv_bridge import CvBridge      # ROS与OpenCV图像转换类

import cv2                          # Opencv图像处理库


class ImagePublisher(Node):
    def __init__(self, name):
        super().__init__(name)

        # 创建发布者对象（消息类型、话题名、队列长度）
        self.publisher_ = self.create_publisher(Image, 'image_raw', 10)  
        # 创建一个定时器（单位为秒的周期，定时执行的回调函数）
        self.timer = self.create_timer(0.1, self.timer_callback)         
        # 创建一个视频采集对象，驱动相机采集图像（相机设备号）
        self.cap = cv2.VideoCapture(0)                                   
        # 创建一个图像转换对象，用于稍后将OpenCV的图像转换成ROS的图像消息
        self.cv_bridge = CvBridge()                                      

    # 回调函数
    def timer_callback(self):
         # 一帧一帧读取图像
        ret, frame = self.cap.read()                                    
        
        if ret == True:                                                  
            # 发布图像消息
            self.publisher_.publish(
                self.cv_bridge.cv2_to_imgmsg(frame, 'bgr8'))             

        # 输出日志信息，提示已经完成图像话题发布
        self.get_logger().info('Publishing video frame')                 
        

def main(args=None):
    rclpy.init(args=args)

    node = ImagePublisher("topic_webcam_pub")
    rclpy.spin(node)
    node.destroy_node()

    rclpy.shutdown()
