import os
import sys

# 自动把当前项目的根目录塞进 Python 的最优先级搜寻路径中
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))