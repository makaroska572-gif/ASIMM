from PIL import Image, ImageDraw

def generate_asimm_icon():
    # Рисуем в высоком разрешении (512x512), чтобы линии при сжатии были идеально гладкими
    size = 512
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # 1. Фон: современный закругленный квадрат (squircle) в темном цвете
    margin = 20
    draw.rounded_rectangle(
        [margin, margin, size - margin, size - margin],
        radius=110,
        fill="#161b22",
        outline="#3b82f6",
        width=16
    )

    # 2. Декоративное кольцо конвертации (голубая дуга со стрелкой)
    ring_margin = 75
    draw.arc(
        [ring_margin, ring_margin, size - ring_margin, size - ring_margin],
        start=35,
        end=325,
        fill="#3b82f6",
        width=22
    )

    # Треугольник-стрелка на конце дуги
    draw.polygon(
        [(395, 135), (435, 185), (365, 195)],
        fill="#3b82f6"
    )

    # 3. Стильная геометрическая буква «A» (ASIMM) по центру
    # Левая ножка
    draw.line([(256, 145), (175, 360)], fill="#ffffff", width=34)
    # Правая ножка
    draw.line([(256, 145), (337, 360)], fill="#ffffff", width=34)
    # Перекладина с зеленым акцентом (цвет кнопки запуска в твоем UI)
    draw.line([(195, 290), (317, 290)], fill="#28a745", width=28)

    # Сглаживаем вершину буквы
    draw.ellipse([239, 132, 273, 166], fill="#ffffff")

    # Сохраняем в мультиразмерный файл .ico (Windows сама выберет нужный размер под экран)
    icon_sizes = [(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)]
    img.save("asimm.ico", format="ICO", sizes=icon_sizes)
    print("Готово! Иконка asimm.ico успешно создана.")

if __name__ == "__main__":
    generate_asimm_icon()
