import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

conn = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS student (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(30), rollno VARCHAR(10), branch VARCHAR(20))")
conn.commit()

while True:
    print("--- STUDENT MENU ---")
    print("1. Add    2. Show All    3. Find")
    print("4. Update 5. Delete      6. View by Branch")
    print("7. Count Student per Branch")
    print("8. Branch with Highest Enrollment")
    print("9. Sort Student By (Name or Branch)")
    print("10. Exit")
    
    ch = int(input("Choose: "))
    
    if ch == 1:
        name = input("Name: ")
        roll = input("Roll No: ")
        branch = input("Branch: ")
        cursor.execute("INSERT INTO student (name, rollno, branch) VALUES (%s,%s,%s)", (name, roll, branch))
        conn.commit()
        print("Added!")
    
    elif ch == 2:
        cursor.execute("SELECT * FROM student")
        for row in cursor.fetchall():
            print(f"ID:{row[0]} {row[1]} ({row[2]}) {row[3]}")
    
    elif ch == 3:
        roll = input("Roll No: ")
        cursor.execute("SELECT * FROM student WHERE rollno=%s", (roll,))
        row = cursor.fetchone()
        if row: print(f"Found: {row[1]} {row[3]}")
        else: print("Not found")
    
    elif ch == 4:
        roll = input("Roll No to update: ")
        name = input("New name: ")
        branch = input("New branch: ")
        cursor.execute("UPDATE student SET name=%s, branch=%s WHERE rollno=%s", (name, branch, roll))
        conn.commit()
        print("Updated!")
    
    elif ch == 5:
        roll = input("Roll No to delete: ")
        cursor.execute("DELETE FROM student WHERE rollno=%s", (roll,))
        conn.commit()
        print("Deleted!")
    
    elif ch == 6:
        branch = input("Branch name: ")
        cursor.execute("SELECT * FROM student WHERE branch=%s", (branch,))
        for row in cursor.fetchall():
            print(f"{row[1]} ({row[2]})")
    elif ch == 7:
        cursor.execute("SELECT branch, COUNT(*) FROM student GROUP BY branch")
        for row in cursor.fetchall():
            print(f"Branch: {row[0]} | Total Student: {row[1]}")
    elif ch == 8:
        cursor.execute("SELECT branch, COUNT(*) AS total FROM student GROUP BY branch ORDER BY total DESC LIMIT 1")
        row = cursor.fetchone()
        if row:
            print(f"Highest Enrollment: {row[0]} ({row[1]} students)")
        else:
            print("No data available")
    elif ch == 9:
        print("1. Sort by Name")
        print("2. Sort by Branch")
        opt = int(input("Choose: "))
        
        if opt == 1:
            cursor.execute("SELECT * FROM student ORDER BY branch")
        elif opt == 2:
            cursor.execute("SELECT * FROM student ORDER BY branch")
        else:
            print("Invalid option")
            continue
        for row in cursor.fetchall():
            print(f"{row[1]} ({row[2]}) - {row[3]}")
            
    elif ch == 10:
        break

conn.close()