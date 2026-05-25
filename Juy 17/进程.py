"""
多任务概念：
    在同一时间内执行多个任务

多任务的执行方式
    并发：在一段时间内交替执行任务（单核CPU）
    并行:并行地执行多任务，始终有多个软件一起执行（多核CPU）
"""
# 导入进程包
import multiprocessing
import os

# def work1():
#     print(os.getpid())
#     print("1正在工作中")
#
# def work2():
#     print("2正在工作中")
#     print(os.getpid())
#
# # 创建主进程
# if __name__ == '__main__':
#     # 创建子进程1
#     work1_process = multiprocessing.Process(target=work1, name="work1")
#     # 创建子进程2
#     work2_process = multiprocessing.Process(target=work2)
#     # 启动子进程
#     work1_process.start()
#     work2_process.start()

# 获取当前子进程编号
# os.getpid()

# 获取当前主进程编号
# os.getppid()

# 获取当前进程名
# multiprocessing.current_process()

# 创建带有参数的进程
def wokr3(num1, num2):
    for i in range(num1, num2):
        print("执行中......")
if __name__ == '__main__':
    m = multiprocessing.Process(target=wokr3, kwargs={"num1":2, "num2":6})
    # 主进程的守护(主进程结束后子进程结束)
    m.daemon = True

    m.start()