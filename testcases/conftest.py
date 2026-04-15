# testcases/conftest.py
import sys
import os

# 获取项目根目录 (demo_locust 文件夹)
# __file__ 是当前文件的路径，../.. 表示往上走两级
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 如果项目根目录不在 Python 的搜索路径中，就把它插入进去
if project_root not in sys.path:
    sys.path.insert(0, project_root)

print(f" 已添加项目根目录到环境变量: {project_root}")