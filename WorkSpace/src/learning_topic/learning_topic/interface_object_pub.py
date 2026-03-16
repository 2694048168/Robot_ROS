#!/usr/bin/env python3
# -*- coding: utf-8 -*-

'''
@File: interface_object_pub.py
@Python Version: 3.12.1
@Author: Wei Li (Ithaca)
@Email: weili_yzzcq@163.com
@Blog: https://2694048168.github.io/blog/
@Date: 2026-02-05
@copyright Copyright (c) 2026 Wei Li
@Description: ROS2 节点 实现 发布话题
'''

import rclpy                                      
from rclpy.node import Node                       
from sensor_msgs.msg import Image                  # 图像消息类型
from cv_bridge import CvBridge                     # ROS与OpenCV图像转换类
from learning_interface.msg import ObjectPosition  # 自定义的目标位置消息

import numpy as np                                 # Python数值计算库
import cv2                                         # Opencv图像处理库

lower_red = np.array([0, 90, 128])                 # 红色的HSV阈值下限
upper_red = np.array([180, 255, 255])              # 红色的HSV阈值上限


class ImageSubscriber(Node):
    def __init__(self, name):
        # ROS2节点父类初始化
        super().__init__(name)                                 
         # 创建订阅者对象（消息类型、话题名、订阅者回调函数、队列长度） 
        self.sub = self.create_subscription(
            Image, 'image_raw', self.listener_callback, 10)    
        
        # 创建发布者对象（消息类型、话题名、队列长度）
        self.pub = self.create_publisher(
            ObjectPosition, "object_position", 10)              

        # 创建一个图像转换对象，用于OpenCV图像与ROS的图像消息的互相转换
        self.cv_bridge = CvBridge()                             

        self.objectX = 0
        self.objectY = 0   

    def object_detect(self, image):      
        hsv_img = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)        
        # 图像二值化
        mask_red = cv2.inRange(hsv_img, lower_red, upper_red) 

        # 图像中轮廓检测  
        contours, hierarchy = cv2.findContours(
            mask_red, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)     
        for cnt in contours:   
            # 去除一些轮廓面积太小的噪声                                 
            if cnt.shape[0] < 150:
                continue
            
            # 得到苹果所在轮廓的左上角xy像素坐标及轮廓范围的宽和高
            (x, y, w, h) = cv2.boundingRect(cnt)                
            
            # 将苹果的轮廓勾勒出来
            cv2.drawContours(image, [cnt], -1, (0, 255, 0), 2)  
            # 将苹果的图像中心点画出来
            cv2.circle(image, (int(x+w/2), int(y+h/2)), 5,      
                       (0, 255, 0), -1)   
        
            self.objectX = int(x+w/2)
            self.objectY = int(y+h/2)

        # 使用OpenCV显示处理后的图像效果
        cv2.imshow("object", image)                             
        cv2.waitKey(50)

    def listener_callback(self, data):
        # 输出日志信息，提示已进入回调函数
        self.get_logger().info('Receiving video frame')         
        
        # 将ROS的图像消息转化成OpenCV图像
        image = self.cv_bridge.imgmsg_to_cv2(data, 'bgr8')      
        position = ObjectPosition()
        # 苹果检测
        self.object_detect(image)                               
        position.x, position.y = int(self.objectX), int(self.objectY)
        # 发布目标位置
        self.pub.publish(position)                              
        

def main(args=None):
    rclpy.init(args=args)

    # 创建ROS2节点对象并进行初始化
    node = ImageSubscriber("interface_object_pub")              
    rclpy.spin(node)
    node.destroy_node()

    rclpy.shutdown()
