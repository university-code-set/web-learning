import socket
def main():
    # 创建套接字对象
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # 设置套接字复用
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, True)
    # 绑定端口号
    server.bind(("", 9091))
    # 设置最大监听数
    server.listen(128)
    while True:
        # 等待接收客户端的连接请求
        new_socket, ip_port = server.accept()
        # 设置接收数据最大值
        recv_data = new_socket.recv(4096)

        if len(recv_data) == 0:
            print("关闭浏览器")
            new_socket.close()
            return
        # 对接收的二进制数据进行解码
        data = recv_data.decode("utf-8")
        print(f"接收到的客户端数据为：{data}")
        # 根据指定的字符串进行分割，最大分割次数为2
        request_list = data.split(" ", maxsplit=2)# maxsplit:最大分割次数
        # 获取请求资源路径
        request_path = request_list[1]
        print(request_path)
        # 判断当前的请求是否是根目录，如果条件成立，返回指定首页数据
        if request_path == "D:":
            request_path = r"D:\Web全栈\July 29/login.html"
        try:
            # 动态打开指定文件
            with open("login.html", "rb") as file:
                # 读取文件数据
                f_data = file.read()
        except Exception as e:
            # 请求的资源不存在，返回404数据
            # 响应行
            response_line = "http/1.1 404 Not Found\r\n"
            # 响应头
            response_header = "server:PWS1.0\r\n"
            with open("error.html", "rb") as file:
                file_data = file.read()
            # 返回响应体
            response_body = file_data
            # 拼接响应报文
            response_data = (response_line + response_header + "\r\n").encode("utf-8") + response_body
            # 发送数据
            new_socket.send(response_data)
        else:
            # 响应行
            response_line = "HTTP/1.1 200 ok\r\n"# r为回车，n为换行
            # 响应头
            response_header = "server:PWS1.0\r\n"
            # 响应体
            response_body = f_data
            # 拼接响应报文
            response_data = (response_line + response_header + "\r\n").encode("utf-8")
            # 发送数据
            new_socket.send(response_data)
        finally:
            # 关闭服务端与客户端的套接字
            new_socket.close()
if __name__ == '__main__':
    main()