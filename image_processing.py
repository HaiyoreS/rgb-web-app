from PIL import Image
import numpy as np

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt


def reorder_channels(input_path, output_path, order):
    """
    Перестановка цветовых каналов RGB.
    """

    with Image.open(input_path) as image:

        img_array = np.array(
            image.convert("RGB")
        )

    channel_map = {
        "R": 0,
        "G": 1,
        "B": 2
    }

    indices = [
        channel_map[channel]
        for channel in order
    ]

    new_img = img_array[:, :, indices]

    result = Image.fromarray(new_img)

    result.save(output_path)


def create_histogram(input_path, output_path):
    """
    Построение гистограммы распределения цветов.
    """

    with Image.open(input_path) as image:

        img_array = np.array(
            image.convert("RGB")
        )

    plt.figure(figsize=(8, 5))

    plt.hist(
        img_array[:, :, 0].ravel(),
        bins=256,
        color="red",
        alpha=0.5,
        label="Red"
    )

    plt.hist(
        img_array[:, :, 1].ravel(),
        bins=256,
        color="green",
        alpha=0.5,
        label="Green"
    )

    plt.hist(
        img_array[:, :, 2].ravel(),
        bins=256,
        color="blue",
        alpha=0.5,
        label="Blue"
    )

    plt.title("Распределение цветов")
    plt.xlabel("Яркость")
    plt.ylabel("Количество пикселей")

    plt.legend()

    plt.tight_layout()

    plt.savefig(output_path)

    plt.close()


def create_horizontal_mean_plot(
    input_path,
    output_path
):
    """
    Среднее значение цвета по горизонтали.
    """

    with Image.open(input_path) as image:

        img_array = np.array(
            image.convert("RGB")
        )

    horizontal_mean = img_array.mean(
        axis=(1, 2)
    )

    plt.figure(figsize=(8, 4))

    plt.plot(horizontal_mean)

    plt.title(
        "Среднее значение цвета по горизонтали"
    )

    plt.xlabel("Номер строки")
    plt.ylabel("Средняя яркость")

    plt.tight_layout()

    plt.savefig(output_path)

    plt.close()


def create_vertical_mean_plot(
    input_path,
    output_path
):
    """
    Среднее значение цвета по вертикали.
    """

    with Image.open(input_path) as image:

        img_array = np.array(
            image.convert("RGB")
        )

    vertical_mean = img_array.mean(
        axis=(0, 2)
    )

    plt.figure(figsize=(8, 4))

    plt.plot(vertical_mean)

    plt.title(
        "Среднее значение цвета по вертикали"
    )

    plt.xlabel("Номер столбца")
    plt.ylabel("Средняя яркость")

    plt.tight_layout()

    plt.savefig(output_path)

    plt.close()