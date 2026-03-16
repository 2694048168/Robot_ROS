#!/bin/bash

PACKAGE_NAME="learning_pkg_python"
WORKSPACE_DIR="$HOME/develop_workspace"

echo "=== 诊断 ROS2 包: $PACKAGE_NAME ==="
echo

echo "1. 检查工作空间..."
if [ -d "$WORKSPACE_DIR" ]; then
    echo "   工作空间目录: $WORKSPACE_DIR 存在"
else
    echo "   ERROR: 工作空间目录不存在!"
    exit 1
fi

echo
echo "2. 检查包源码..."
if [ -d "$WORKSPACE_DIR/src/$PACKAGE_NAME" ]; then
    echo "   包源码目录存在"
    echo "   包内容:"
    ls -la "$WORKSPACE_DIR/src/$PACKAGE_NAME/"
else
    echo "   ERROR: 包源码目录不存在!"
fi

echo
echo "3. 检查环境变量..."
echo "   ROS_DISTRO: $ROS_DISTRO"
echo "   ROS_PACKAGE_PATH:"
echo "$ROS_PACKAGE_PATH" | tr ':' '\n' | sed 's/^/   /'

echo
echo "4. 检查包是否在 ROS2 包列表中..."
if ros2 pkg list | grep -q "$PACKAGE_NAME"; then
    echo "   SUCCESS: 包已注册到 ROS2"
else
    echo "   ERROR: 包未在 ROS2 包列表中找到"
fi

echo
echo "5. 检查 install 目录..."
if [ -d "$WORKSPACE_DIR/install/$PACKAGE_NAME" ]; then
    echo "   SUCCESS: 包已安装到 install 目录"
else
    echo "   WARNING: 包未在 install 目录中找到"
fi

echo
echo "6. 检查可执行文件..."
if [ -f "$WORKSPACE_DIR/install/$PACKAGE_NAME/lib/$PACKAGE_NAME/node_helloworld_class" ] || \
   [ -f "$WORKSPACE_DIR/install/$PACKAGE_NAME/lib/python3.*/site-packages/$PACKAGE_NAME/node_helloworld_class.py" ]; then
    echo "   SUCCESS: 节点文件存在"
else
    echo "   WARNING: 未找到节点可执行文件"
fi