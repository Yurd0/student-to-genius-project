# Блок 5. Задания 37–43. Финальный экзамен и путь гения

def final_project_idea(s, skills):
    best = max(skills, key=skills.get)
    ideas = {
        "Программист": f"Сервис автоматизации учёбы с упором на {best}",
        "Дизайнер": f"Интерактивный тренажёр с визуализацией {best}",
        "Аналитик": f"Дашборд личного прогресса и анализ {best}",
    }
    return ideas.get(s.get("специализация", ""), f"Исследование по теме {best}")

print("Идея финального проекта:", final_project_idea(student, skills))

PROJECT_QUESTIONS = [
    "Что делает ваш проект?",
    "Какие алгоритмы использованы?",
    "Какой результат вы оценили?",
]

def defend_project(s):
    score = 0
    for q in PROJECT_QUESTIONS:
        print("Вопрос:", q)
        print("   Ответ: рассказываю про свой проект")
        score += random.randint(1, 5)
    total = score + s["интеллект"] // 2 + s["креативность"] // 2
    print("Баллы защиты:", total, "—", "успешно" if total >= 12 else "нужно доработать")
    return total >= 12

print()
defend_project(student)

def genius_index(s, skills):
    """Индекс гениальности от 0 до 1000."""
    value = (s["интеллект"] * 15 + s["креативность"] * 15 + s["упорство"] * 15
             + s["опыт"] + s["уровень"] * 20 + len(s["ачивки"]) * 10
             + sum(skills.values()) * 0.3)
    return min(1000, int(value))

index = genius_index(student, skills)
print("\nИндекс гениальности:", index)

GREATS = {"Эйнштейн": 950, "Тесла": 900, "Тьюринг": 970}

def compare_with_greats(index):
    return sorted(GREATS.items(), key=lambda item: abs(item[1] - index))

print("Ближе всего к:", compare_with_greats(index)[0])

from PIL import Image, ImageDraw, ImageFont
from matplotlib import font_manager
from IPython.display import display

def cert_font(size=32):
    return ImageFont.truetype(font_manager.findfont("DejaVu Sans"), size)

def make_certificate(name, index, path="data/certificate.png"):
    image = Image.new("RGB", (800, 500), "white")
    draw = ImageDraw.Draw(image)
    draw.rectangle([20, 20, 780, 480], outline="black", width=4)
    draw.text((250, 70), "СЕРТИФИКАТ ГЕНИЯ", fill="black", font=cert_font(36))
    draw.text((350, 190), name, fill="black", font=cert_font(40))
    draw.text((300, 260), f"Индекс: {index}", fill="black", font=cert_font(30))
    draw.text((300, 320), datetime.date.today().strftime("%d.%m.%Y"), fill="black", font=cert_font(26))
    image.save(path)
    return path

cert = make_certificate(student["имя"], index)
print("Сертификат сохранён:", cert)
display(Image.open(cert))

def dashboard(s, levels, skills):
    fig, axes = plt.subplots(2, 2, figsize=(10, 7))
    axes[0, 0].plot(range(1, len(levels) + 1), levels, color="black")
    axes[0, 0].set_title("Уровень за семестр")
    axes[0, 1].bar(list(skills), list(skills.values()), color="0.6")
    axes[0, 1].tick_params(axis="x", rotation=45)
    axes[0, 1].set_title("Навыки")
    axes[1, 0].bar(["Интеллект", "Креативность", "Упорство"],
                   [s["интеллект"], s["креативность"], s["упорство"]], color="0.4")
    axes[1, 0].set_title("Характеристики")
    axes[1, 1].axis("off")
    axes[1, 1].text(0.05, 0.5, f"Индекс гениальности: {index}", fontsize=14)
    plt.tight_layout()
    plt.show()

dashboard(student, levels, skills)

# Задание 43. Рефакторинг: type hints и docstrings
def xp_for_level(level: int) -> int:
    """Возвращает количество опыта для перехода с уровня level на следующий."""
    return int(100 * level ** 1.5)

def average_score(scores: list[int]) -> int:
    """Средний балл по списку целых чисел; 0 для пустого списка."""
    return sum(scores) // len(scores) if scores else 0

print("Рефакторинг: xp_for_level(3) =", xp_for_level(3),
      "| average_score([4, 5, 3]) =", average_score([4, 5, 3]))

save_profile(student)
print("Профиль сохранён:", load_profile()["имя"], "| ачивки:", student["ачивки"])
