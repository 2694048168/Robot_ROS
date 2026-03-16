#!/usr/bin/env python3
# -*- coding: utf-8 -*-

'''
@File: service_adder_client.py
@Python Version: 3.12.1
@Author: Wei Li (Ithaca)
@Email: weili_yzzcq@163.com
@Blog: https://2694048168.github.io/blog/
@Date: 2026-02-01
@copyright Copyright (c) 2026 Wei Li
@Description: ROS2 节点 服务的 客户端
'''

import sys

import rclpy                        
from rclpy.node import Node
from learning_interface.srv import AddTwoInts # 自定义的服务接口     


class AdderClient(Node):
    def __init__(self, name):
        super().__init__(name)

        # 创建服务客户端对象（服务接口类型，服务名）
        self.client = self.create_client(AddTwoInts, 'add_two_ints')             
        
        # 循环等待服务器端成功启动
        while not self.client.wait_for_service(timeout_sec=1.0):                  
            self.get_logger().info('service not available, waiting again...') 

        # 创建服务请求的数据对象
        self.request = AddTwoInts.Request()                                                                         

    # 创建一个发送服务请求的函数
    def send_request(self):                                                     
        self.request.a = int(sys.argv[1])
        self.request.b = int(sys.argv[2])

        # 异步方式发送服务请求                 
        self.future = self.client.call_async(self.request)
        

def main(args=None):
    rclpy.init(args=args)

    node = AdderClient("service_adder_client")
    # 发送服务请求
    node.send_request()

    # ROS2系统正常运行
    while rclpy.ok():                                                           
        # 循环执行一次节点
        rclpy.spin_once(node)                                                     

        # 数据是否处理完成
        if node.future.done():                                    
            try:
                # 接收服务器端的反馈数据
                response = node.future.result()                                   
            except Exception as e:
                node.get_logger().info(
                    'Service call failed %r' % (e,))
            else:
                # 将收到的反馈信息打印输出
                node.get_logger().info(                                           
                    'Result of add_two_ints: for %d + %d = %d' % 
                    (node.request.a, node.request.b, response.sum))
            break

    node.destroy_node()
    rclpy.shutdown()
