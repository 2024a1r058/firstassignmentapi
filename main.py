from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "Welcome to my first FastAPI assignment"
    }



@app.get("/about")
def about():
    return {
        "student_name": "Arjun Saproo",
        "course": "FastAPI",
        "topic": "First API Assignment",
        "status": "Learning"
    }



@app.get("/trainer")
def trainer():
    return {
        "name": "Hemanth",
        "role": "Trainer",
        "subject": "FastAPI"
    }



@app.get("/courses")
def courses():
    return [
        {
            "id": 1,
            "name": "Python Basics",
            "duration": "1 Week"
        },
        {
            "id": 2,
            "name": "FastAPI",
            "duration": "2 Weeks"
        },
        {
            "id": 3,
            "name": "SQL Basics",
            "duration": "1 Week"
        }
    ]



@app.get("/students")
def students():
    return [
        {
            "id": 1,
            "name": "Arjun",
            "course": "Python",
            "city": "Jammu"
        },
        {
            "id": 2,
            "name": "Rahul",
            "course": "FastAPI",
            "city": "Delhi"
        },
        {
            "id": 3,
            "name": "Priya",
            "course": "SQL",
            "city": "Mumbai"
        },
        {
            "id": 4,
            "name": "Rohit",
            "course": "Python",
            "city": "Hyderabad"
        },
        {
            "id": 5,
            "name": "Neha",
            "course": "FastAPI",
            "city": "Bangalore"
        }
    ]



@app.get("/college")
def college():
    return {
        "college_name": "ABC College of Engineering",
        "location": "Jammu",
        "department": "Computer Science",
        "current_module": "FastAPI Basics"
    }


@app.get("/technologies")
def technologies():
    return [
        "Python",
        "FastAPI",
        "JSON",
        "HTTP",
        "REST API"
    ]