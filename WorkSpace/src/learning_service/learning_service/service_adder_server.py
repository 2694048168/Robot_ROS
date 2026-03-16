#!/usr/bin/env python3
# -*- coding: utf-8 -*-

'''
@File: service_adder_server.py
@Python Version: 3.12.1
@Author: Wei Li (Ithaca)
@Email: weili_yzzcq@163.com
@Blog: https://2694048168.github.io/blog/
@Date: 2026-02-01
@copyright Copyright (c) 2026 Wei Li
@Description: ROS2 节点 服务的 服务端
'''

import rclpy                        
from rclpy.node import Node
from learning_interface.srv import AddTwoInts # 自定义的服务接口     


class AdderServer(Node):
    def __init__(self, name):
        super().__init__(name)

        # 创建服务器对象（接口类型、服务名、服务器回调函数
        self.srv = self.create_service(AddTwoInts, 'add_two_ints', self.adder_callback)

    # 创建回调函数，执行收到请求后对数据的处理
    def adder_callback(self, request, response):                                           
        # 完成加法求和计算，将结果放到反馈的数据中
        response.sum = request.a + request.b                                               
        # 输出日志信息，提示已经完成加法求和计算
        self.get_logger().info(f"Incoming request\na: {request.a} b: {request.b}")   
        # 反馈应答信息
        return response                                                                    
        

def main(args=None):
    rclpy.init(args=args)

    node = AdderServer("service_adder_server")
    # 循环等待ROS2退出
    rclpy.spin(node)                           

    node.destroy_node()
    rclpy.shutdown()
