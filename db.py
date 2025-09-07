import psycopg2

class User_info:
    def __init__(self):
        self.connect = psycopg2.connect(
            host="localhost",
            user="postgres",
            database="db",
            password="123456"
        )
        cursor = self.connect.cursor()
        self.create_table()

    def create_table(self):
        self.connect.cursor().execute("""
            CREATE TABLE IF NOT EXISTS daily_works (
                id SERIAL ,
                username VARCHAR(255),
                works VARCHAR(255),
                done BOOLEAN DEFAULT TRUE
            );""")

    print("Table yaraldi")

    def insert_user_info(self, user, vazifalar):
        self.connect.cursor().execute("""
                INSERT INTO daily_works (username, works)
                VALUES (%s, %s)
            """, (user, vazifalar))
        self.connect.commit()

        print("Ma'lumotlar saqlandi")

    def get_info(self):
        self.connect.cursor().execute("""
                SELECT *
                FROM daily_works
            """)
        return self.connect.cursor.fetchall()
    def change_column_info(self):
        self.connect.cursor().execute("""
                UPDATE daily_works
                SET done = true
            """)
User_info()