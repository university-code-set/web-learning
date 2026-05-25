import threading
import socket
def handle(new_client, ip_port):
    while True:
        recv_data = new_client.recv(1024)
        if len(recv_data) != 0:
            data = recv_data.decode("gbk")
            print(f"接收到的客户端数据为：{data}")
            send = "我已接收到客户端发送的数据"
            send_data = send.encode("gbk")
            new_client.send(send_data)
        else:
            new_client.close()
if __name__ == '__main__':
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, True)
    server.bind(("", 9090))
    server.listen(128)
    while True:
        new_client, ip_port = server.accept()
        thread = threading.Thread(target=handle, args=(new_client, ip_port))
        thread.setDaemon(True)
        thread.start()