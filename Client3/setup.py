import SQLite

dataBase = SQLite.SQLite('client.db')
dataBase.create_table("chats", {"sender":"text(20)", "chat":"text(255)"})
dataBase.close()