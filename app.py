# -*- coding: utf-8 -*-
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, FileResponse
from models import User, UserWithAge, Feedback

print("### ЗАПУСТИЛСЯ ЭТОТ app.py ###")
app = FastAPI()

# Хранилище отзывов
feedbacks = []

# =========================
# 🌟 Задание 1.1
# =========================

@app.get("/")
def read_root():
    return {"message": "Добро пожаловать в моё приложение FastAPI!"}


# =========================
# 🌟 Задание 1.2
# =========================

@app.get("/html", response_class=HTMLResponse)
def get_html():
    return FileResponse("index.html")


# =========================
# 🌟 Задание 1.3
# =========================

@app.post("/calculate")
def calculate(num1: int, num2: int):
    return {"result": num1 + num2}


# =========================
# 🌟 Задание 1.4
# =========================

user_instance = User(
    name="Ваше Имя и Фамилия",
    id=1
)

@app.get("/users")
def get_user():
    return user_instance


# =========================
# 🌟 Задание 1.5
# =========================

@app.post("/user")
def check_user(user: UserWithAge):
    is_adult = user.age >= 18
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": is_adult
    }


# =========================
# 🌟 Задание 2.1 + 2.2
# =========================

@app.post("/feedback")
def create_feedback(feedback: Feedback):
    feedbacks.append(feedback)
    return {
        "message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."
    }