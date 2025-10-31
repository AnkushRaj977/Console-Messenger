from tkinter import *
from socket import *
from threading import *
from SQLite import *

def send():
    try:
        query = value.get()
        print(query)
        conn.send(f'{name} {query}'.encode("utf-8"))
        dataBase.insert_data("chats", ["sender", "chat"], ('You', query))
    except Exception as e:
        print(e)
def make_objects():
    side_bar.pack(side=LEFT, fill='y')

    label_frame.pack(side=TOP, fill="x")

    friends.pack(side=BOTTOM, fill='both')

    chat_info.pack(side=TOP, fill="x",padx=10, pady=10)

    chat.pack(side=RIGHT, fill='both')

    type_message.pack(side=BOTTOM, fill='x', pady=20, padx=10)
    chat_area.pack(fill="both")
    # show_chats()


    # Adding widget
    label.pack(padx=int(root.winfo_screenheight()/4)-60, pady=25)
    friend_info.pack(pady=10, side=LEFT, padx=10)

    send.pack(side=RIGHT)
    message.pack(padx=5, pady=10, fill="x")

def receive():
    try:
        while True:
            try:
                dataBase2 = SQLite("client.db")
                message2 = conn.recv(8096).decode('utf-8')
                lst = message2.split()
                sender2 = lst[0]
                del lst[0]
                msg2 = ' '.join(lst)
                print(msg2)
                print(sender2)
                if sender2 == name:
                    dataBase2.insert_data("chats", ["sender", "chat"], ('You', f'{msg2}'))
                    Label(frame, text=f'You: {msg2}').pack()
                else:
                    dataBase2.insert_data("chats", ["sender", "chat"], (f'{sender2}', f'{msg2}'))
                    Label(frame, text=f'{sender2}: {msg2}').pack()
            except Exception as e:
                print(e)
                break
    except Exception as e:
        print(e)

if __name__ == '__main__':
    try:
        name = 'Ankush'
        conn = socket(AF_INET, SOCK_STREAM)
        PORT = 9899
        host = "localhost"
        conn.connect((host, PORT))
        print('connected')
        print(conn)
        conn.send(name.encode('utf-8'))
    except Exception as e:
        print(e)
    dataBase = SQLite("client.db")
    chat_list = dataBase.fetch_data("chats")
    frames = []
    Labels = []
    root = Tk()
    root.resizable(0,0)
    root.state('zoomed')
    root.title("ChatBox")
    root.configure(bg="#87FFFD")
    value = StringVar()
    width=int(root.winfo_screenwidth())

    side_bar = Frame(root, width=root.winfo_width(), height=root.winfo_height(), borderwidth=10, bg='#00f2ff')
    label_frame = Frame(side_bar)
    friends = Frame(side_bar)
    chat_info= Frame(root, bg="#007bff")
    chat = Frame(root)
    type_message = Frame(chat, bg="#F776F6")
    chat_area = Listbox(chat, bg="red",height=int(chat.winfo_height()*(9/10)))
    label = Label(label_frame, text='Friends List1')
    friend_info = Label(chat_info, text='Ankush', font=("Times New Roman", 30), bg="#007bff", fg="#ffffff")
    send = Button(type_message, text='Send->', command=send)
    message = Entry(type_message, font=("Arial", 20), bg="#FED0A6", width=width, textvariable=value)

    make_objects()
    canvas = Canvas(chat_area, height=800, bg="orange")
    # Label(canvas).pack()
    scroll_y = Scrollbar(chat_area, orient="vertical", command=canvas.yview)

    frame = Frame(canvas, bg='black')
    n=0
    # group of widgets
    for i in range(len(chat_list)):
        frames.append(f"Frame{i}")
        Labels.append(f"list{i}")
    for c in chat_list:
        sender = c[0]
        msg = c[1]
        frames[n] = Frame(frame, bg='blue', width=canvas.winfo_reqwidth())
        Labels[n] = Label(frames[n], text=msg)
        if sender=='You':
            frames[n].pack(fill="x", side=TOP)
            Labels[n].pack(side=RIGHT)
        else:
            frames[n].pack(fill="x")
            Labels[n].pack(side=LEFT)
        n+=1
    # put the frame in the canvas
    canvas.create_window(0, 0, anchor='se', window=frame.pack(fill="x"))
    canvas.update_idletasks()
    canvas.configure(scrollregion=canvas.bbox('all'),
                     yscrollcommand=scroll_y.set)

    canvas.pack(fill='x', expand=True)
    scroll_y.pack(fill='y', side='right')
    recv_thread = Thread(target=receive)
    recv_thread.start()
    root.mainloop()
