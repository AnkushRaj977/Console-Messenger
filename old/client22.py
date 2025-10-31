from socket import *
from threading import *
import time
import tqdm
import os


class recv(Thread):
    def run(self):
        connected = True
        while connected:
            message = conn.recv(4096).decode(FORMAT)
            if message == "Receiving file":
                SendOrRecv().recv_file()
                pass
            print(message)


class Send(Thread):
    def run(self):
        while 1:
            message = input()
            if message == "exit":
                conn.close()
                time.sleep(2)
                exit()
                time.sleep(2)
                break
            if message == "file":
                SendOrRecv().send_file()
            conn.send(message.encode(FORMAT))


class SendOrRecv:

    def send_file(self):
        conn.send("Receiving file".encode(FORMAT))
        SEPARATOR = "<SEPARATOR>"
        BUFFER_SIZE = 4096
        filename = "..\\hello.pptx"
        filesize = os.path.getsize(filename)
        print("[+] Connected.")
        conn.send(f"{filename}{SEPARATOR}{filesize}".encode())
        progress = tqdm.tqdm(range(filesize), f"Sending {filename}", unit="B", unit_scale=True, unit_divisor=1024)
        with open(filename, "rb") as f:
            for _ in progress:
                bytes_read = f.read(BUFFER_SIZE)
                if not bytes_read:
                    break
                conn.sendall(bytes_read)
                progress.update(len(bytes_read))
            conn.sendall("done".encode(FORMAT))
            print("done")

    def recv_file(self):
        BUFFER_SIZE = 4096
        SEPARATOR = "<SEPARATOR>"
        received = conn.recv(BUFFER_SIZE).decode()
        filename, filesize = received.split(SEPARATOR)
        filename = os.path.basename(filename)
        filesize = int(filesize)
        print(filename, filesize)
        progress = tqdm.tqdm(range(filesize), f"Receiving {filename}", unit="B", unit_scale=True, unit_divisor=1024)
        with open(filename, "wb") as f:
            for _ in progress:
                bytes_read = conn.recv(BUFFER_SIZE)
                if bytes_read == b'donefile':
                    break
                f.write(bytes_read)
                progress.update(len(bytes_read))
            print("finish")


if __name__ == '__main__':
    conn = socket(AF_INET, SOCK_STREAM)
    PORT = 5674
    host = "127.0.0.1"
    ADDRESS = (host, PORT)
    FORMAT = "utf-8"
    conn.connect(ADDRESS)
    conn.send('Connection successful!'.encode(FORMAT))
    t1 = recv()
    t2 = Send()
    t1.start()
    t2.start()
