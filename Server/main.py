from socket import *
from threading import *

def receive(cli):
    global client_conn
    while True:
        message = cli.recv(8096).decode(decode_format)
        print(message)
        for clt in clients:
            clt.send(message.encode(decode_format))

if __name__ == '__main__':
    decode_format = 'utf-8'
    host = "localhost"
    port = 9899
    server = socket(AF_INET, SOCK_STREAM)
    server.bind((host, port))
    print(f"server has started on host : {host}, port : {port}")
    clients = []
    nickname = []
    client_conn = []
    server.listen()
    while 1:
        client, address = server.accept()
        print(address)
        client_name = client.recv(1024).decode(decode_format)
        clients.append(client)
        nickname.append(client_name)
        print(clients)
        print(nickname)
        recv_thread = Thread(target=receive, args=(client, ))
        recv_thread.start()
        print("started")
