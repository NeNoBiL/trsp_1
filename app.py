from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, JSONResponse
from pydantic import ValidationError
import uvicorn
from typing import List

# Импортируем модели из models.py
from models import User, UserAge, Feedback, FeedbackValidated

# Создаем экземпляр приложения
# Имя app можно менять (Задание 1.1)
application = FastAPI(title="Контрольная работа №1")

# --- Задание 1.1: Корневой маршрут ---
@application.get("/")
async def read_root():
    # Изначально было: return {"message": "Добро пожаловать в моё приложение FastAPI!"}
    # После проверки авторелоада меняем на:
    return {"message": "Авторелоад действительно работает"}

# --- Задание 1.2: Возврат HTML страницы ---
@application.get("/html", response_class=FileResponse)
async def get_html():
    # Возвращаем HTML файл. Убедитесь, что путь к файлу указан верно.
    return FileResponse("index.html")

# --- Задание 1.3: POST /calculate ---
@application.post("/calculate")
async def calculate_numbers(num1: int, num2: int):
    # FastAPI автоматически преобразует query параметры или тело запроса (form-data)
    # Для простоты используем query параметры.
    # Если нужно принимать JSON, лучше создать Pydantic модель.
    result = num1 + num2
    return {"num1": num1, "num2": num2, "sum": result}

# --- Задание 1.4: GET /users ---
# Создаем экземпляр пользователя согласно заданию
user_instance = User(name="Ваше Имя Фамилия", id=1)  # Замените на свои данные

@application.get("/users", response_model=User)
async def get_user():
    return user_instance

# --- Задание 1.5: POST /user (проверка на взрослого) ---
@application.post("/user")
async def check_adult(user: UserAge):
    is_adult = user.age >= 18
    # Возвращаем исходные данные + новое поле
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": is_adult
    }

# Хранилище для отзывов (в памяти)
feedback_storage: List[Feedback] = []

# --- Задание 2.1: POST /feedback (простая версия) ---
@application.post("/feedback")
async def create_feedback(feedback: Feedback):
    # Сохраняем отзыв в список
    feedback_storage.append(feedback)
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}

# --- Задание 2.2: POST /feedback с валидацией (расширенная версия) ---
# Новый эндпоинт с валидацией
# Хранилище для валидированных отзывов
feedback_validated_storage: List[FeedbackValidated] = []

@application.post("/feedback/validated")
async def create_feedback_validated(feedback: FeedbackValidated):
    # Валидация происходит автоматически благодаря модели FeedbackValidated
    # Сохраняем отзыв
    feedback_validated_storage.append(feedback)
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}

# Точка входа для запуска через python app.py (необязательно, для удобства)
if __name__ == "__main__":
    uvicorn.run("app:application", host="127.0.0.1", port=8000, reload=True)