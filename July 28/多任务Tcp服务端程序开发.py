import socket
import threading
# 定义函数用来处理客户端请求的任务
def handle(new_client):
    # 接收客户端的数据
    while True:
        recv_data = new_client.recv(1024)
        if len(recv_data) != 0:
            # 接收数据
            data = recv_data.decode("gbk")
            print(f"接收到的客户端数据为：{data}")
            # 发送数据
            send = "已经接收到客户端的数据"
            send_data = send.encode("gbk")
            new_client.send(send_data)
        else:
            print("客户端已经下线了")
            # 关闭服务器与客户端的连接（终止通信）
            new_client.close()

if __name__ == '__main__':
    sever = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sever.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, True)
    sever.bind(("", 9090))
    sever.listen(128)
    while True:
        # 等待接收客户端的连接请求
        new_client, Ip_port = sever.accept()
        # 当客户端和服务端连接成功后，创建子线程，让子线程专门负责接收客户端的请求
        thread = threading.Thread(target=handle, args=(new_client, Ip_port))
        # 守护主线程，（主线程退出之后，子线程销毁）
        thread.setDaemon(True)
        thread.start()