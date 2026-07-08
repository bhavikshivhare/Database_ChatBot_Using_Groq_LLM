import sqlite3

connection = sqlite3.connect('student.db')

cursor = connection.cursor()

table_info = '''CREATE TABLE STUDENT(NAME VARCHAR(30),CLASS  VARCHAR(25),SECTION VARCHAR(25),MARKS INT)'''

cursor.execute(table_info)
cursor.execute('''INSERT INTO STUDENT VALUES('AMIT','DATA SCIENCE','C','95')''')
cursor.execute('''INSERT INTO STUDENT VALUES('SAHIL','DATA ANALYST','A','90')''')
cursor.execute('''INSERT INTO STUDENT VALUES('BHAVIK','AI ENGINEER','B','99')''')
cursor.execute('''INSERT INTO STUDENT VALUES('POOJA','DATA ENGINEERING','A','89')''')
cursor.execute('''INSERT INTO STUDENT VALUES('JOHN','TECH','D','75')''')
cursor.execute('''INSERT INTO STUDENT VALUES('JUILE','DATA SCIENCE','A','91')''')
cursor.execute('''INSERT INTO STUDENT VALUES('JAY','DATA SCIENCE','B','88')''')


print('The inserted Records are: ')

data = cursor.execute('''SELECT * FROM STUDENT''')

for row in data:
    print(row)


connection.commit()

connection.close()