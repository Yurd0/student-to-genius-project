# Блок 2. Задания 10–18. Ветвления, события, специализации
EVENTS = [
    ("Вы нашли редкую книгу", {"интеллект": 2}),
    ("Вы проспали лекцию", {"интеллект": -1, "упорство": -1}),
    ("Вы выиграли хакатон", {"опыт": 30, "креативность": 1}),
    ("Вы помогли однокурснику", {"упорство": 1, "опыт": 5}),
    ("Вы посмотрели полезный доклад", {"креативность": 2}),
]

def random_event(s):
    text, change = random.choice(EVENTS)
    for key, value in change.items():
        s[key] = max(0, s[key] + value)
    add_diary(s, text)
    log(f"Событие: {text} {change}")
    return text

print("Случайное событие:", random_event(student))

SPECIALIZATIONS = {
    "1": ("Программист", {"опыт": 1.3, "интеллект": 2}),
    "2": ("Дизайнер", {"опыт": 1.2, "креативность": 2}),
    "3": ("Аналитик", {"опыт": 1.4, "интеллект": 1, "упорство": 1}),
}

def choose_specialization(s, code):
    if code not in SPECIALIZATIONS:
        print("Такой специализации нет")
        return
    name, bonus = SPECIALIZATIONS[code]
    s["специализация"] = name
    s["коэффициент_опыта"] = bonus["опыт"]
    for key in ("интеллект", "креативность", "упорство"):
        s[key] += bonus.get(key, 0)
    log("Специализация: " + name)

choose_specialization(student, "1")
print("Специализация:", student["специализация"], "| коэффициент опыта:", student["коэффициент_опыта"])

# Задание 16. Безопасный целочисленный ввод: в авто-прогоне ответы берутся из очереди
_answers = []

def ask_int(prompt, lo, hi):
    raw = str(_answers.pop(0)) if _answers else input(prompt)
    try:
        value = int(raw)
    except ValueError:
        value = lo
    if not (lo <= value <= hi):
        value = lo
    print(f"{prompt}{raw}")
    return value

def guess_number(s):
    global _answers
    _answers = [50, 50, 40, 30, 20]
    secret = random.randint(1, 100)
    for attempt in range(1, 6):
        guess = ask_int(f"Попытка {attempt}. Число 1–100: ", 1, 100)
        if guess == secret:
            s["опыт"] += 20
            log("Игра «Угадай число»: победа")
            print("Угадали! +20 опыта")
            return True
        print("Загаданное число больше" if guess < secret else "Загаданное число меньше")
    s["упорство"] = max(0, s["упорство"] - 2)
    print(f"Не угадали, было {secret}. −2 упорства")
    return False

print("\nИгра «Угадай число»:")
guess_number(student)

QUESTIONS = [
    ("Сколько будет 2 ** 3?", ["6", "8", "9"], 1),
    ("Какой тип у значения [1, 2]?", ["список", "строка", "словарь"], 0),
    ("Что выведет len('кот')?", ["2", "3", "4"], 1),
    ("Какой оператор проверяет неравенство?", ["!=", "==", "not"], 0),
    ("Сколько раз выполнится for i in range(3)?", ["2", "3", "4"], 1),
]

def aptitude_test():
    global _answers
    _answers = [2, 1, 2, 1, 2]
    score = 0
    for n, (question, options, right) in enumerate(QUESTIONS, 1):
        print(f"\n{n}. {question}")
        for j, option in enumerate(options, 1):
            print(f"   {j}. {option}")
        answer = ask_int("Ответ: ", 1, len(options)) - 1
        if answer == right:
            score += 1
    print(f"\nПравильных ответов: {score} из {len(QUESTIONS)}")
    print("Потенциал гения:", score * 20, "из 100")
    return score * 20

print("\nТест на способности:")
aptitude_test()

def update_status(s):
    if s["упорство"] < 5:
        s["статус"] = "Выгорание"
        s["опыт"] //= 2
    elif s["интеллект"] > 20:
        s["статус"] = "Одарённый"
    else:
        s["статус"] = "Ученик"
    log("Статус: " + s["статус"])
    return s["статус"]

print("\nСтатус:", update_status(student))

def decision_tree():
    fig, ax = plt.subplots(figsize=(7, 4))
    for (x, y), label in zip([(1.6, 1), (1.6, 0), (1.6, -1)],
                             ["Программист", "Дизайнер", "Аналитик"]):
        ax.annotate("", xy=(x, y), xytext=(0, 0), arrowprops=dict(arrowstyle="->", color="black"))
        ax.text(x + 0.05, y, label, va="center")
    ax.text(0, 0.15, "Старт", ha="center")
    ax.set_xlim(-0.5, 2.6); ax.set_ylim(-1.5, 1.5)
    ax.axis("off"); ax.set_title("Дерево выбора специализации")
    plt.show()

decision_tree()

# Задание 17. Всё пишется в журнал game_log.txt
print("\nЖурнал game_log.txt:")
print(open("game_log.txt", encoding="utf-8").read())
