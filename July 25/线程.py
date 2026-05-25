"""
线程
    cpu调度的基本单位，属于进程的分支，一个进程至少有一个线程（主线程）
    线程是Python程序中实现多任务的另外一种方式
    线程之间的执行是无序的，顺序不固定
    主线程会等待所有子线程执行完毕后再结束
    线程是共享全局变量的
"""
# 导入线程库
import threading
import time
def sing():
    for i in range(3):
        print("正在唱歌")
        # time.sleep(1)
def dance():
    for i in range(3):
        print("正在跳舞")
        # time.sleep(1)
# 创建主进程
if __name__ == '__main__':
    # 创建子线程
    sing = threading.Thread(target=sing)
    dance = threading.Thread(target=dance)
    # 启动线程
    sing.start()
    sing.join()
    dance.start()