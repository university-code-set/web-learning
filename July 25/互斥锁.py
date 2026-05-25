"""
互斥锁
    作用是保证多个线程访问共享数据不会出现数据错误问题
    加上互斥锁，多任务瞬间变成单任务，性能会下降
"""
import threading
# # 创建锁
# l = threading.Lock()
# # 上锁
# l.acquire()
# # 释放锁
# l.release()
m = threading.Lock()
i = 0
def num1():
    global i
    # 上锁
    m.acquire()
    for j in range(5):
        i = i + j
        print(i)

def num2():
    m.release()
    print(f"i:{i}")
if __name__ == '__main__':
    work1 = threading.Thread(target=num1)
    work2 = threading.Thread(target=num2)
    work1.start()
    work1.join()# 优先运行work1
    work2.start()
