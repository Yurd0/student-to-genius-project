# ОП.06. Проект «Сколько шагов от ученика до гения». Блок 1. Задания 1–9
import json, os, random, math, datetime
import matplotlib.pyplot as plt
import pandas as pd

os.makedirs("data", exist_ok=True)
student = {"имя": "Глеб", "возраст": 17, "уровень": 1, "опыт": 0,
           "интеллект": 5, "креативность": 5, "упорство": 5,
           "ачивки": [], "дневник": []}

def xp_for_level(level):
    return int(100 * level ** 1.5)

def log(text):
    with open("game_log.txt", "a", encoding="utf-8") as f:
        f.write(f"{datetime.datetime.now():%d.%m.%Y %H:%M:%S} | {text}\n")

def show_profile(s):
    print("-" * 44)
    print(f"{s['имя']}, {s['возраст']} лет | уровень {s['уровень']} | опыт {s['опыт']}/{xp_for_level(s['уровень'])}")
    print(f"Интеллект {s['интеллект']} | Креативность {s['креативность']} | Упорство {s['упорство']}")
    print("Достижения:", ", ".join(s["ачивки"]) or "нет")
    print("-" * 44)

show_profile(student)
print("\nXP по уровням:")
for lvl in range(1, 11):
    print(f"  {lvl:>2} -> {xp_for_level(lvl)}")

def spend_points(s, i=0, c=0, p=0, limit=10):
    if min(i, c, p) < 0 or i + c + p > limit:
        print("Некорректное распределение очков")
        return False
    s["интеллект"] += i; s["креативность"] += c; s["упорство"] += p
    log(f"Очки: интеллект +{i}, креативность +{c}, упорство +{p}")
    return True

spend_points(student, 4, 3, 3)

TALENTS = [("Острый ум", {"интеллект": 2}), ("Творческая искра", {"креативность": 2}),
           ("Железная воля", {"упорство": 2}), ("Универсал", {"интеллект": 1, "креативность": 1, "упорство": 1})]

def apply_talent(s):
    name, bonus = random.choice(TALENTS)
    for k, v in bonus.items():
        s[k] += v
    s["ачивки"].append("Талант: " + name)
    return name

print("Случайный талант:", apply_talent(student))

def radar_chart(s):
    labels = ["Интеллект", "Креативность", "Упорство"]
    values = [s["интеллект"], s["креативность"], s["упорство"]]
    angles = [i * 2 * math.pi / 3 for i in range(3)]
    values += values[:1]; angles += angles[:1]
    fig, ax = plt.subplots(figsize=(5, 5), subplot_kw={"polar": True})
    ax.plot(angles, values, color="black", lw=2)
    ax.fill(angles, values, color="0.6", alpha=0.35)
    ax.set_xticks(angles[:-1]); ax.set_xticklabels(labels)
    ax.set_title("Стартовые характеристики")
    plt.show()

radar_chart(student)

def save_profile(s, path="data/student_profile.json"):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(s, f, ensure_ascii=False, indent=2)

def load_profile(path="data/student_profile.json"):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

save_profile(student)
print("Имя из файла:", load_profile()["имя"])

ACHIEVEMENTS = [("Интеллектуал", lambda s: s["интеллект"] > 10), ("Творец", lambda s: s["креативность"] > 10),
                ("Стойкий", lambda s: s["упорство"] > 10), ("Начало пути", lambda s: s["уровень"] >= 2),
                ("Летописец", lambda s: len(s["дневник"]) >= 3)]

def check_achievements(s):
    for name, rule in ACHIEVEMENTS:
        if rule(s) and name not in s["ачивки"]:
            s["ачивки"].append(name); print("Достижение:", name)
    return s["ачивки"]

def add_diary(s, text):
    s["дневник"].append(f"{datetime.date.today():%d.%m.%Y} — {text}")

add_diary(student, "Создан профиль студента")
add_diary(student, "Распределены стартовые очки")
add_diary(student, "Получен первый талант")
check_achievements(student)
for entry in student["дневник"][-5:]:
    print("  ", entry)
