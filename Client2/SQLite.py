import sqlite3

class SQLite:
    def __init__(self, database):
        try:
            self.conn = sqlite3.connect(database)
            self.cursor = self.conn.cursor()
            self.cw_table = None
            self.columns = []
            self.cw_table = None
        except Exception as e:
            print(e)

    def sql(self, query):
        self.cursor.execute(query)
        self.conn.commit()

    def create_table(self, table_name, column_datatype_in_dict):
        self.cw_table = table_name
        column = column_datatype_in_dict
        list_column = []
        for keys in column:
            datatype = f"{keys} {column[keys]}"
            self.columns.append(keys)
            print(datatype)
            list_column.append(datatype)
        final = ', '.join(list_column)
        qur = f'''create table {table_name}({final})'''
        self.cursor.execute(qur)
        self.conn.commit()

    def insert_data(self, table_name, columns, values):
        self.cw_table = table_name
        print(table_name)
        qur = f'''insert into {table_name}({",".join(columns)}) values {values}'''
        self.cursor.execute(qur)
        self.conn.commit()

    def fetch_data(self,table, fetch_one=False):
        self.cursor.execute(f'''select * from {table}''')
        if fetch_one:
            return self.cursor.fetchone()
        else:
            return self.cursor.fetchall()

    def fetch_condition(self, table_name, conditional_col, condition):
        qur = f'''select * from {table_name} where {conditional_col} {condition}'''
        return self.cursor.execute(qur)

    def close(self):
        self.conn.close()
        print("closed")