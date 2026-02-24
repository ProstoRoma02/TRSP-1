from fastapi import FastAPI
from fastapi.responses import FileResponse
from models import User, UserAge, Feedback
import models

# Создаём экземпляр приложения
app = FastAPI()

# Задание 1.1

@app.get("/")
async def root():
    return {"message": "Добро пожаловать в моё приложение FastAPI!"}

# Задание 1.2

@app.get("/html")
async def get_html():
    """Возвращает HTML-страницу из файла index.html"""
    return FileResponse("index.html")

# Задание 1.3* (POST /calculate)

from pydantic import BaseModel

class Numbers(BaseModel):
    num1: float
    num2: float

@app.post("/calculate")
async def calculate(nums: Numbers):
    return {"result": nums.num1 + nums.num2}

# Задание 1.4
# Создаём экземпляр пользователя (модель User из models.py)
user_instance = models.User(name="Айрапетян Ромик", id=1)  

@app.get("/users")
async def get_user():
    return user_instance

# Задание 1.5* (POST /user)

@app.post("/user")
async def create_user(user: UserAge):
    is_adult = user.age >= 18
    return {"name": user.name, "age": user.age, "is_adult": is_adult}

# Задание 2.1 и 2.2* (POST /feedback)
# Хранилище отзывов (список)
feedbacks = []

@app.post("/feedback")
async def create_feedback(feedback: Feedback):
    feedbacks.append(feedback)
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}

# (необязательно) GET для просмотра всех отзывов
@app.get("/feedbacks")
async def get_feedbacks():
    return feedbacks