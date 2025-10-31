import socket
import tqdm
import os

host = "127.0.0.1"
port = 5001
s = socket.socket()
s.connect((host, port))
SEPARATOR = "<SEPARATOR>"
BUFFER_SIZE = 4096
filename = "..\\security.py"
filesize = os.path.getsize(filename)
print(f"[+] Connecting to {host}:{port}")
print("[+] Connected.")
s.send(f"{filename}{SEPARATOR}{filesize}".encode())
progress = tqdm.tqdm(range(filesize), f"Sending {filename}", unit="B", unit_scale=True, unit_divisor=1024)
with open(filename, "rb") as f:
    for _ in progress:
        bytes_read = f.read(BUFFER_SIZE)
        if not bytes_read:
            break
        s.sendall(bytes_read)
        progress.update(len(bytes_read))
s.close()