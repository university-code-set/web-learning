"""
创建tcp服务端套接字
设置端口号复用
绑定端口号
设置监听
等待接受客户端的连接请求
接收客户端的数据
发送数据到客户端
关闭服务器和客户端套接字
关闭服务器套接字
"""
import socket

# 创建tcp服务端套接字
# AF_INET6:IPv6
# AF_INET:IPv4
sever = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 设置端口号复用（服务端程序退出端口号立即释放）
# SOL_SOCKET：表示当前套接字
# SO_REUSEADDR：表示复用端口号选项
# True：表示开启复用
# 且顺序不能调换
sever.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, True)

# 绑定端口号
# IP可以直接写双引号：表示本机IP
# sever.bind((IP, 端口号))
sever.bind(("", 9091))

# 设置监听
# 128：表示最大等待连接的个数
sever.listen(128)

# 等待接受客户端的连接请求
new_client, ip_port = sever.accept()
print("IP和端口号为：", ip_port)

# 接收客户端的数据
recv_data = new_client.recv(1024)
# 对二进制数据进行解码变成字符串
data = recv_data.decode("gbk")
print("接收客户端的数据为：", data)

# 发送数据到客户端
send_data = "已收到客户端发送的数据！"
send = send_data.encode("gbk")
new_client.send(send)

# 关闭服务器和客户端套接字，表示与客户端终止通信
new_client.close()

# 关闭服务器套接字，表示服务端不再等待接收客户端的连接请求
sever.close()