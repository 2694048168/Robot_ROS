#!/usr/bin/env python3
# -*- coding: utf-8 -*-

'''
@File: service_object_cilent.py
@Python Version: 3.12.1
@Author: Wei Li (Ithaca)
@Email: weili_yzzcq@163.com
@Blog: https://2694048168.github.io/blog/
@Date: 2026-02-10
@copyright Copyright (c) 2026 Wei Li
@Description: ROS2 Launch启动脚本配置文件
'''

import os

from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
   config = os.path.join(
      get_package_share_directory('learning_launch'),
      'config',
      'turtlesim.yaml'
      )

   return LaunchDescription([
      Node(
         package='turtlesim',
         executable='turtlesim_node',
         name='sim',
         parameters=[config]
      )
   ])
