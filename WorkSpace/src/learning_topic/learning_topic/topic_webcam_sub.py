#!/usr/bin/env python3
# -*- coding: utf-8 -*-

'''
@File: topic_webcam_sub.py
@Python Version: 3.12.1
@Author: Wei Li (Ithaca)
@Email: weili_yzzcq@163.com
@Blog: https://2694048168.github.io/blog/
@Date: 2026-02-01
@copyright Copyright (c) 2026 Wei Li
@Description: ROS2 节点 实现 图像数据的话题订阅
'''

import rclpy                            
from rclpy.node import Node             
from sensor_msgs.msg import Image       # 图像消息类型
from cv_bridge import CvBridge          # ROS与OpenCV图像转换类

import cv2                              
import numpy as np                      

lower_red = np.array([0, 90, 128])      # 红色的HSV阈值下限
upper_red = np.array([180, 255, 255])   # 红色的HSV阈值上限


class ImageSubscriber(Node):
    def __init__(self, name):
        super().__init__(name)

        # 创建订阅者对象（消息类型、话题名、订阅者回调函数、队列长度）
        self.sub = self.create_subscription(
            Image, 'image_raw', self.listener_callback, 10)    
        
        # 创建一个图像转换对象，用于OpenCV图像与ROS的图像消息的互相转换
        self.cv_bridge = CvBridge()                             

    # 回调函数
    def listener_callback(self, data):
        # 输出日志信息，提示已进入回调函数
        self.get_logger().info('Receiving video frame')         
        # 将ROS的图像消息转化成OpenCV图像
        image = self.cv_bridge.imgmsg_to_cv2(data, 'bgr8')      
        self.object_detect(image) 

    def object_detect(self, image):
        hsv_img = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)        
        # 图像二值化
        mask_red = cv2.inRange(hsv_img, lower_red, upper_red)
        # 图像中轮廓检测
        contours, hierarchy = cv2.findContours(
            mask_red, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)     

        # 去除一些轮廓面积太小的噪声
        for cnt in contours:                                    
            if cnt.shape[0] < 150:
                continue

            # 得到苹果所在轮廓的左上角xy像素坐标及轮廓范围的宽和高
            (x, y, w, h) = cv2.boundingRect(cnt)                
            # 将苹果的轮廓勾勒出来
            cv2.drawContours(image, [cnt], -1, (0, 255, 0), 2)  
            # 将苹果的图像中心点画出来
            cv2.circle(image, (int(x+w/2), int(y+h/2)), 5,
                       (0, 255, 0), -1)                         

        # 使用OpenCV显示处理后的图像效果
        cv2.imshow("object", image)                             
        cv2.waitKey(10)
        

def main(args=None):
    rclpy.init(args=args)

    node = ImageSubscriber("topic_webcam_sub")
    rclpy.spin(node)
    node.destroy_node()

    rclpy.shutdown()
