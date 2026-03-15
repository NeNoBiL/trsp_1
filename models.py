from pydantic import BaseModel, Field, field_validator
from typing import Optional
import re

# --- Задание 1.4 ---
class User(BaseModel):
    name: str
    id: int

# --- Задание 1.5 ---
class UserAge(BaseModel):
    name: str
    age: int

# --- Задание 2.1 ---
class Feedback(BaseModel):
    name: str
    message: str

# --- Задание 2.2 (расширенная модель с валидацией) ---
class FeedbackValidated(BaseModel):
    name: str = Field(..., min_length=2, max_length=50, description="Имя должно быть от 2 до 50 символов")
    message: str = Field(..., min_length=10, max_length=500, description="Сообщение должно быть от 10 до 500 символов")

    # Кастомная валидация для поля message
    @field_validator('message')
    @classmethod
    def check_bad_words(cls, v: str) -> str:
        # Список нежелательных слов (в нижнем регистре для проверки)
        bad_words = ['кринг', 'рофл', 'вайб']
        # Приводим сообщение к нижнему регистру для поиска
        message_lower = v.lower()
        for word in bad_words:
            # Используем регулярное выражение для поиска слова как целого (с учетом окончаний)
            # \b - граница слова, позволяет находить слова в любом падеже
            if re.search(rf'\b{word}\w*\b', message_lower):
                raise ValueError('Использование недопустимых слов')
        return v
