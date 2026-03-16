#!/usr/bin/env python3
# -*- coding: utf-8 -*-

'''
@File: service_object_client.py
@Python Version: 3.12.1
@Author: Wei Li (Ithaca)
@Email: weili_yzzcq@163.com
@Blog: https://2694048168.github.io/blog/
@Date: 2026-02-05
@copyright Copyright (c) 2026 Wei Li
@Description: ROS2 节点 服务的 客户端
'''


import rclpy                        
from rclpy.node import Node
from learning_interface.srv import GetObjectPosition # 自定义的服务接口


class objectClient(Node):
    def __init__(self, name):
        super().__init__(name)                                                                  # ROS2节点父类初始化
        self.client = self.create_client(GetObjectPosition, 'get_target_position')
        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('service not available, waiting again...')
        self.request = GetObjectPosition.Request()
                    
    def send_request(self):
        self.request.get = True
        self.future = self.client.call_async(self.request)
        

def main(args=None):
    rclpy.init(args=args)

    # 创建ROS2节点对象并进行初始化
    node = objectClient("service_object_client")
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
                    'Result of object position:\n x: %d y: %d' %
                    (response.x, response.y))
            break

    node.destroy_node()
    rclpy.shutdown()
