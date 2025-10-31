from socket import *
from threading import *
# import os
# import tqdm


class recv(Thread):
    def run(self):
        connected = True
        while connected:
            try:
                message = conn.recv(4096).decode(FORMAT)
                # if message == "Receiving file":
                #     SendOrRecv().recv_file()
                #     pass
                print(message)
                for c in clients:
                    c.send(message.encode(FORMAT))
            except Exception as e:
                print(e)
        conn.close()


class Send:
    def run(self):
        while 1:
            message = input()
            for c in clients:
                c.send(message.encode(FORMAT))


# class SendOrRecv:
#
#     def send_file(self):
#         conn.send("Receiving file".encode(FORMAT))
#         SEPARATOR = "<SEPARATOR>"
#         BUFFER_SIZE = 4096
#         filename = "..\\hello.pptx"
#         filesize = os.path.getsize(filename)
#         print("[+] Connected.")
#         conn.send(f"{filename}{SEPARATOR}{filesize}".encode())
#         progress = tqdm.tqdm(range(filesize), f"Sending {filename}", unit="B", unit_scale=True, unit_divisor=1024)
#         with open(filename, "rb") as f:
#             for _ in progress:
#                 bytes_read = f.read(BUFFER_SIZE)
#                 if not bytes_read:
#                     break
#                 conn.sendall(bytes_read)
#                 progress.update(len(bytes_read))
#             conn.sendall("done".encode(FORMAT))
#             print("done")
#
#     def recv_file(self):
#         BUFFER_SIZE = 4096
#         SEPARATOR = "<SEPARATOR>"
#         received = conn.recv(BUFFER_SIZE).decode()
#         filename, filesize = received.split(SEPARATOR)
#         filename = os.path.basename(filename)
#         filesize = int(filesize)
#         print(filename, filesize)
#         progress = tqdm.tqdm(range(filesize), f"Receiving {filename}", unit="B", unit_scale=True, unit_divisor=1024)
#         with open(filename, "wb") as f:
#             for _ in progress:
#                 bytes_read = conn.recv(BUFFER_SIZE)
#                 if bytes_read == b'donefile':
#                     break
#                 f.write(bytes_read)
#                 progress.update(len(bytes_read))
#             print("finish")


if __name__ == '__main__':
    clients = []
    FORMAT = "utf-8"
    host = gethostbyname(gethostname())
    port = 5674
    Address = (host, port)
    server = socket()
    server.bind(Address)
    print("server is working on " + host)
    server.listen(1)
    print("Connecting to clients...")
    while 1:
        conn, address = server.accept()
        clients.append(conn)
        print("New client connected from address: ", conn)
        try:
            t2 = recv()
            t3 = Send()
            t2.start()
            t3.start()
        except Exception as e:
            print(e)
