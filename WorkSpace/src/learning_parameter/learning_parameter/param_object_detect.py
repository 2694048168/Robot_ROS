#!/usr/bin/env python3
# -*- coding: utf-8 -*-

'''
@File: param_object_detect.py
@Python Version: 3.12.1
@Author: Wei Li (Ithaca)
@Email: weili_yzzcq@163.com
@Blog: https://2694048168.github.io/blog/
@Date: 2026-02-08
@copyright Copyright (c) 2026 Wei Li
@Description: ROS2 参数化控制目标检测阈值
'''

import rclpy                      
from rclpy.node import Node       
from sensor_msgs.msg import Image # 图像消息类型
from cv_bridge import CvBridge    # ROS与OpenCV图像转换类

import cv2                        
import numpy as np                

lower_red = np.array([0, 90, 128])     # 红色的HSV阈值下限
upper_red = np.array([180, 255, 255])  # 红色的HSV阈值上限


class ImageSubscriber(Node):
  def __init__(self, name):
    super().__init__(name)                                    
    # 创建订阅者对象（消息类型、话题名、订阅者回调函数、队列长度）
    self.sub = self.create_subscription(Image,                   
                  'image_raw', self.listener_callback, 10) 

    # 创建一个图像转换对象，用于OpenCV图像与ROS的图像消息的互相转换
    self.cv_bridge = CvBridge()                             

    # 创建一个参数，表示阈值上限
    self.declare_parameter('red_h_upper', 0)                
    # 创建一个参数，表示阈值下限
    self.declare_parameter('red_h_lower', 0)                
    
  def object_detect(self, image):
    # 读取阈值上限的参数值
    upper_red[0] = self.get_parameter('red_h_upper').get_parameter_value().integer_value      
    # 读取阈值下限的参数值
    lower_red[0] = self.get_parameter('red_h_lower').get_parameter_value().integer_value      

    # 通过日志打印读取到的参数值
    self.get_logger().info('Get Red H Upper: %d, Lower: %d' % (upper_red[0], lower_red[0]))   
    
    hsv_img = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)                                          
    mask_red = cv2.inRange(hsv_img, lower_red, upper_red)                                     
    contours, hierarchy = cv2.findContours(mask_red, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)    
    for cnt in contours:                                                                      
        if cnt.shape[0] < 150:
            continue
            
        (x, y, w, h) = cv2.boundingRect(cnt)                                      
        cv2.drawContours(image, [cnt], -1, (0, 255, 0), 2)                        
        cv2.circle(image, (int(x+w/2), int(y+h/2)), 5, (0, 255, 0), -1)           
        
    cv2.imshow("object", image)                                                   
    cv2.waitKey(50)
       
  def listener_callback(self, data):
    # 输出日志信息，提示已进入回调函数
    self.get_logger().info('Receiving video frame')     

    # 将ROS的图像消息转化成OpenCV图像
    image = self.cv_bridge.imgmsg_to_cv2(data, "bgr8")  

    self.object_detect(image)


def main(args=None):
    rclpy.init(args=args)

    # 创建ROS2节点对象并进行初始化
    node = ImageSubscriber("param_object_detect")       
    # 循环等待ROS2退出
    rclpy.spin(node)                           

    node.destroy_node()
    rclpy.shutdown()
