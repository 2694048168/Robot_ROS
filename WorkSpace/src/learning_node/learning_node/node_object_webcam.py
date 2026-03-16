#!/usr/bin/env python3
# -*- coding: utf-8 -*-

'''
@File: node_object_webcam.py
@Python Version: 3.12.1
@Author: Wei Li (Ithaca)
@Email: weili_yzzcq@163.com
@Blog: https://2694048168.github.io/blog/
@Date: 2026-01-30
@copyright Copyright (c) 2026 Wei Li
@Description: ROS2 节点 实现驱动相机并识别相机中红色物体
'''

import rclpy
from rclpy.node import Node

import cv2
import numpy as np

# -------- global varilable --------
lower_red = np.array([0, 90, 128]) # red-color HSV lower threshold
upper_red = np.array([180, 255, 255]) # red-color HSV upper threshold


def object_detect(image):
    # color from BRG into HSV space
    hsv_img = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    # 图像二值化
    mask_img = cv2.inRange(hsv_img, lower_red, upper_red)
    # 图像轮廓检测
    contours, hierarchy = cv2.findContours(mask_img, cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)

    # 通过面积筛选噪点
    for cnt in contours:
        if cnt.shape[0] < 150: # pixel
            continue

        # 轮廓的左上角(x,y)像素坐标以及轮廓范围的宽和高
        (x, y, w, h) = cv2.boundingRect(cnt)

        # 绘制勾勒 轮廓
        cv2.drawContours(image, [cnt], -1, (0, 255, 0), 2)

        # 绘制图像中心
        cv2.circle(image, (int(x+w/2), int(y+h/2)), 5, (0, 255, 0), -1)

    # 显示处理后图像
    cv2.imshow(image)
    cv2.waitKey(50) # ms
    

def main(args=None):
    rclpy.init(args=args)

    node = Node("node_object_webcam")
    node.get_logger().info("ROS2 Node to detect Red-Color Object in image")

    cap = cv2.VideoCapture(0)
    while rclpy.ok():
        ret, image = cap.read()
        if ret == True:
            object_detect(image)
    
    node.destroy_node()
    rclpy.shutdown()
