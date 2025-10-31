from tkinter import *
from SQLite import *

def make_objects():
    chat.pack(side=RIGHT, fill='both')
    type_message.pack(side=BOTTOM, fill='x', pady=20, padx=10)
    # sb.pack(side=RIGHT, fill='y')
    chat_area.pack(fill="both")
    send.pack(side=RIGHT)
    message.pack(padx=5, pady=10, fill="x")

if __name__ == '__main__':
    dataBase = SQLite("client.db")
    chat_list = dataBase.fetch_data("chats")
    root = Tk()
    root.resizable(0,0)
    root.state('zoomed')
    root.title("ChatBox")
    value = StringVar()
    width=int(root.winfo_screenwidth())
    chat = Frame(root)
    type_message = Frame(chat, bg="#F776F6")
    sb = Scrollbar(chat, orient=VERTICAL)
    chat_area = Frame(chat,height=int(cha v t.winfo_height()*(9/10)))
    send = Button(type_message, text='Send->')
    message = Entry(type_message, font=("Arial", 20), bg="#FED0A6", width=width)
    canvas = Canvas(root)
    scroll_y = Scrollbar(root, orient="vertical", command=canvas.yview)

    frame = Frame(canvas)
    # group of widgets
    for c in chat_list:
        sender = c[0]
        msg = c[1]
        Label(frame, text=f'{sender}: {msg}').pack()
    # put the frame in the canvas
    canvas.create_window(0, 0, anchor='nw', window=frame)
    # make sure everything is displayed before configuring the scrollregion
    canvas.update_idletasks()

    canvas.configure(scrollregion=canvas.bbox('all'),
                     yscrollcommand=scroll_y.set)

    canvas.pack(fill='both', expand=True, side='left')
    scroll_y.pack(fill='y', side='right')

    make_objects()
    message.config(textvariable=value)
    root.mainloop()