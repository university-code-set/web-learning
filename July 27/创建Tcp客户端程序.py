"""
创建客户端套接字对象
和服务器套接字建立链接
发送数据
接收数据
关闭客户端套接字
"""
import socket
# 创建客户端套接字对象
# family:IP地址的类型（IPv4、IPv6）
# type：传输协议
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 和服务器套接字建立链接
# connect（（host, port））:表示和服务器套接字建立连接
# host表示服务器IP地址
# port表示端口号
client.connect(("192.168.1.39", 9090))

# 发送数据
# send(data) 发送数据，data表示二进制数据
data = "你好"
send_data = data.encode("gbk")
client.send(send_data)

# 接收数据
# recv(buffersize) 表示接收数据，buffersize表示每次接收数据的长度
recv_data = client.recv(1024)# 1024表示每一次接收的最大字节数
# 对二进制数据解码
recv_connect = recv_data.decode("gbk")
print(recv_connect)

# 关闭套接字
client.close()
