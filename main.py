from fastapi import FastAPI
import psycopg2
from pydantic import BaseModel

app = FastAPI()

connection = psycopg2.connect(
    host='localhost',
    port='5432',
    database='postgres',
    user='postgres',
    password='Pass@123'
)

cursor = connection.cursor()

class Student(BaseModel):
    id:int
    name:str
    course:str


@app.get('/')
def get_users_data():
    return { 'message' : 'Welcome to the Student Management Sysyem'}

#Get ALL Students
@app.get('/students')
def get_all_students():
    cursor.execute('SELECT * FROM students')
    rows =cursor.fetchall()
    print(rows)
    result =[]
    for row in rows:
        result.append({
            'id':row[0],
            'name':row[1],
            'course':row[2]
        })
    return result

#Get Single Students
@app.get('/students/{id}')
def get_single_student(id:int):
    cursor.execute('SELECT * FROM students WHERE id=%s',(id,))
    row =cursor.fetchone()
    return {
        'id':row[0],
        'name':row[1],
        'course':row[2]
    }

#Create Students Record
@app.post('/students')
def create_student_record(student: Student):
    cursor.execute('INSERT INTO students VALUES (%s, %s, %s)',(student.id, student.name, student.course))
    connection.commit()
    return{
        'message':'Record Inserted Sucessfully!'
    }

