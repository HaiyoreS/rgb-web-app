from flask import Flask, render_template, request, session
from werkzeug.utils import secure_filename

from image_processing import (
    reorder_channels,
    create_histogram,
    create_horizontal_mean_plot,
    create_vertical_mean_plot
)

from dotenv import load_dotenv

import os
import random
import uuid

load_dotenv()

# Создание Flask-приложения
app = Flask(__name__)

# Секретный ключ для работы с сессиями
app.secret_key = os.getenv("SECRET_KEY", "supersecretkey")

# Каталоги проекта
UPLOAD_FOLDER = "static/uploads"
RESULT_FOLDER = "static/results"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Автоматическое создание папок
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)


def generate_captcha():
    """
    Генерация математической капчи.
    """

    a = random.randint(1, 10)
    b = random.randint(1, 10)

    session["captcha_answer"] = a + b
    session["captcha_question"] = f"{a} + {b}"


@app.route("/", methods=["GET", "POST"])
def index():

    # Переменные для шаблона
    image_name = None
    result_name = None

    histogram_name = None
    horizontal_name = None
    vertical_name = None

    error = None

    # При первом открытии страницы создаём капчу
    if request.method == "GET":
        generate_captcha()

    captcha_question = session.get("captcha_question")

    # Обработка формы
    if request.method == "POST":

        # -------------------------
        # Проверка капчи
        # -------------------------

        try:
            captcha_input = int(request.form.get("captcha"))
        except (TypeError, ValueError):
            captcha_input = None

        if captcha_input != session.get("captcha_answer"):

            error = "Неверная капча!"

            return render_template(
                "index.html",
                image_name=None,
                result_name=None,
                histogram_name=None,
                horizontal_name=None,
                vertical_name=None,
                captcha_question=captcha_question,
                error=error
            )

        # -------------------------
        # Получение файла
        # -------------------------

        file = request.files.get("image")

        if file and file.filename:

            # Безопасное имя файла
            filename = secure_filename(file.filename)

            # Выбранный порядок каналов
            order = request.form.get(
                "channel_order",
                "RGB"
            )

            # Сохранение исходного изображения
            filepath = os.path.join(
                UPLOAD_FOLDER,
                filename
            )

            file.save(filepath)

            image_name = filename

            # -------------------------
            # Изображение после перестановки каналов
            # -------------------------
            unique_id = uuid.uuid4().hex
            result_name = f"{unique_id}_{filename}"

            result_path = os.path.join(
                RESULT_FOLDER,
                result_name
            )

            reorder_channels(
                filepath,
                result_path,
                order
            )

            # -------------------------
            # Гистограмма цветов
            # -------------------------

            histogram_name = f"histogram_{filename}.png"

            histogram_path = os.path.join(
                RESULT_FOLDER,
                histogram_name
            )

            create_histogram(
                filepath,
                histogram_path
            )

            # -------------------------
            # Среднее по горизонтали
            # -------------------------

            horizontal_name = f"horizontal_{filename}.png"

            horizontal_path = os.path.join(
                RESULT_FOLDER,
                horizontal_name
            )

            create_horizontal_mean_plot(
                filepath,
                horizontal_path
            )

            # -------------------------
            # Среднее по вертикали
            # -------------------------

            vertical_name = f"vertical_{filename}.png"

            vertical_path = os.path.join(
                RESULT_FOLDER,
                vertical_name
            )

            create_vertical_mean_plot(
                filepath,
                vertical_path
            )

            # Создаём новую капчу
            generate_captcha()

            captcha_question = session.get(
                "captcha_question"
            )

    return render_template(
        "index.html",
        image_name=image_name,
        result_name=result_name,
        histogram_name=histogram_name,
        horizontal_name=horizontal_name,
        vertical_name=vertical_name,
        captcha_question=captcha_question,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)