import socket
if __name__ == '__main__':
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, True)
    server.bind(("", 9091))
    server.listen(128)
    while True:
        new_socket, ip_port = server.accept()

        recv_data = new_socket.recv(4096)
        data = recv_data.decode("utf-8")
        print(f"接收到的客户端数据为：{data}")

        with open("login.html", "rb") as file:
            # 读取文件数据
            f_data = file.read()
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
            # 关闭服务端与客户端的套接字
            new_socket.close()