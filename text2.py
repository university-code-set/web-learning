import socket
# 创建套接字对象
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# 设置端口复用
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, True)
# 绑定端口号
server.bind(("", 9091))
# 设置最大监听数
server.listen(128)
# 等待客户端的连接请求
new_client, ip_port = server.accept()
# 接收数据
recv_data = new_client.recv(4096)
r_data = recv_data.decode("gbk")
print(f"客户端发送的数据为：{r_data}")
# 发送数据
send_data = "我已接收到客户端发送的数据"
s_data = send_data.encode("gbk")
new_client.send(s_data)

new_client.close()
server.close()

