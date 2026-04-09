# Базовий образ з Python 3.11
FROM python:3.11
# Робоча папка всередині контейнера
WORKDIR /voloshyn
# Копіюємо всі файли в контейнер
COPY . /voloshyn
# Встановлюємо бібліотеку
RUN pip install -r requirements.txt
# Команда запуску програми
CMD ["python", "main.py"]