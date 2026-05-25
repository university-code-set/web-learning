import socket
import threading
# 处理客户端的请求
def handle(new_socket):
    recv_data = new_socket.recv(4096)
    if len(recv_data) == 0:
        print("关闭浏览器了")
        new_socket.close()
        return
    # 对接收的数据进行解码
    r_data = recv_data.decode("utf-8")
    print(r_data)
    # 根据指定字符串进行分割，最大分割次数指定为2
    request_list = r_data.split("", maxsplit=2)# maxsplit 最大分割次数
    # 获取请求资源路径
    request_path = request_list[1]
    print(request_path)
    # 判断当前的请求是否是根目录，如果条件成立，返回指定首页数据
    if request_path == "D:":
        request_path = r"D:\Web全栈\July 29\login.html"
    try:
        # 动态打开指定文件
        with open("July 29\login.html", "rb") as file:
        # 读取文件数据
            file_data = file.read()
    except Exception as e:
        # 请求资源不存在，返回404数据
        # 响应行
        response_line = "http/1.1 404 Not Found\r\n"
        # 响应头
        response_hander = "server:PWS1.0\r\n"
        with open("July 29\login.html", "rb") as file:
            file_data = file.read()
            # 返回响应体
            response_body = file_data
            # 拼接响应报文
            response_data = (response_line + response_hander + "\r\n").encode("utf-8") + response_body
            # 发送数据
            new_socket.send(response_data)
    else:
        # 响应行
        response_line = "HTTP/1.1 200 ok\r\n"
        # 响应头
        response_header = "server:PWS1.0\r\n"
        # 响应体
        response_body = file_data
        # 拼接响应报文
        response_data = (response_line + response_header + "\r\n").encode("utf-8") + response_body
        # 发送数据
        new_socket.send(response_data)
    finally:
        # 关闭服务与客户端的套接字
        new_socket.close()
# 程序入口函数
def main():
    # 创建套接字对象
    sever = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # 设置端口复用
    sever.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, True)
    # 绑定端口号
    sever.bind(("", 9091))
    # 设置最大监听数
    sever.listen(128)
    while True:
        # 等待接收客户端的连接请求
        new_socket, ip_port = sever.accept()
        # 当客户端和服务器建立连接后，创建子线程
        thread = threading.Thread(target=handle, args=(new_socket,))
        # 守护主线程
        thread.setDaemon(True)
        # 启动子线程对应的任务
        thread.start()
if __name__ == '__main__':
    main()