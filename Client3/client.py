from socket import *
from threading import *
from SQLite import *

def send():
    try:
        dataBase = SQLite("client.db")
        while True:
            query = input()
            conn.send(f'{name} {query}'.encode(decode_format))
            dataBase.insert_data("chats",["sender", "chat"], ('You', query))
    except Exception as e:
        print(e)

def receive():
    try:
        database = SQLite("client.db")
        while True:
            try:
                message = conn.recv(8096).decode(decode_format)
                lst = message.split()
                sender = lst[0]
                del lst[0]
                msg = ' '.join(lst)
                if sender == name:
                    database.insert_data("chats", ["sender", "chat"], ('You', f'{msg}'))
                else:
                    database.insert_data("chats", ["sender", "chat"], (f'{sender}', f'{msg}'))
            except Exception as e:
                print(e)
                break
    except Exception as e:
        print(e)



if __name__ == '__main__':
    decode_format = 'utf-8'
    try:
        name = 'Ankush'
        conn = socket(AF_INET, SOCK_STREAM)
        PORT = 9899
        host = "localhost"
        conn.connect((host, PORT))
        print('connected')
        print(conn)
        conn.send(name.encode(decode_format))
        recv_thread = Thread(target=receive)
        recv_thread.start()
        send_thread = Thread(target=send)
        send_thread.start()
    except Exception as e:
        print(e)

