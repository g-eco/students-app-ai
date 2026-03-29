import sqlite3

def create_connection(db_file):
    """ create a database connection to the SQLite database specified by db_file
    :param db_file: database file
    :return: Connection object or None
    """
    conn = None
    try:
        conn = sqlite3.connect(db_file)
        print(f"Connected to database: {db_file}")
    except sqlite3.Error as e:
        print(e)

    return conn

connection = create_connection("student.db")   

cursor = connection.cursor()

table_info = """CREATE TABLE IF NOT EXISTS student (
    NAME VARCHAR(255) NOT NULL,
    CLASS VARCHAR(255) NOT NULL,
    SECTION VARCHAR(255) NOT NULL,
    MARKS INT NOT NULL
);"""

cursor.execute(table_info)

cursor.execute("INSERT INTO student VALUES ('John Doe', '10th Grade', 'A', 85)")
cursor.execute("INSERT INTO student VALUES ('Tim Roe', '11th Grade', 'B', 85)")
cursor.execute("INSERT INTO student VALUES ('Inna Ewre', '10th Grade', 'C', 85)")
cursor.execute("INSERT INTO student VALUES ('Sam Ewe', '12th Grade', 'A', 85)")
cursor.execute("INSERT INTO student VALUES ('Ana Wki', '10th Grade', 'A', 85)")

print("Data inserted successfully")
data = cursor.execute("SELECT * FROM student")
for row in data:
    print(row)


connection.commit()    
connection.close()

