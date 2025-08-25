#!/usr/bin/env python3
"""
测试脚本 - 验证应用结构
"""

try:
    import streamlit
    print("✅ Streamlit 可用")
except ImportError:
    print("❌ Streamlit 未安装")

try:
    import PIL.Image
    print("✅ PIL/Pillow 可用")
except ImportError:
    print("❌ PIL/Pillow 未安装")

try:
    import requests
    print("✅ requests 可用")
except ImportError:
    print("❌ requests 未安装")

try:
    import numpy
    print("✅ numpy 可用")
except ImportError:
    print("❌ numpy 未安装")

try:
    import cv2
    print("✅ OpenCV 可用")
except ImportError:
    print("❌ OpenCV 未安装")

# 检查文件是否存在
import os
files_to_check = ['app.py', 'config.py', 'requirements.txt']

print("\n📁 文件检查:")
for file in files_to_check:
    if os.path.exists(file):
        print(f"✅ {file} 存在")
    else:
        print(f"❌ {file} 不存在")

print("\n🎯 启动命令:")
print("streamlit run app.py")