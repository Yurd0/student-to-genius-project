# Блок 3. Задания 19–27. Циклы и симуляция семестра

def simulate_semester(s, days=100):
    levels, xp = [], []
    for _ in range(days):
        s["опыт"] += 3
        roll = random.random()
        if roll < 0.25:
            s["интеллект"] += 1
        elif roll < 0.5:
            s["креативность"] += 1
        elif roll < 0.75:
            s["упорство"] += 1
        while s["опыт"] >= xp_for_level(s["уровень"]):
            s["опыт"] -= xp_for_level(s["уровень"])
            s["уровень"] += 1
        levels.append(s["уровень"])
        xp.append(s["опыт"])
    return levels, xp

levels, xp = simulate_semester(student)
print("Уровень после семестра:", student["уровень"], "| суммарный опыт:", xp[-1])

plt.figure(figsize=(7, 4))
plt.plot(range(1, len(levels) + 1), levels, color="black")
plt.xlabel("День")
plt.ylabel("Уровень")
plt.title("Рост уровня за семестр")
plt.show()

SKILLS = ["Алгоритмы", "Математика", "Английский", "Дизайн", "Базы данных"]

def study_skill(name, days=10, mentor=False):
    level = 0
    for _ in range(days):
        level = min(100, level + (20 if mentor else 10))
    return level

def study_all(days=10):
    result = {}
    for skill in SKILLS:
        had_mentor = random.random() < 0.3
        result[skill] = study_skill(skill, days, had_mentor)
        if had_mentor:
            print("Встреча с ментором:", skill)
    return result

skills = study_all()
print("Навыки после 10 дней:", skills)

def optimize_hours(hours, skills):
    for _ in range(hours):
        weakest = min(skills, key=skills.get)
        if skills[weakest] < 100:
            skills[weakest] += 1
    return skills

base = {skill: random.randint(0, 30) for skill in SKILLS}
print("До:", base)
print("После 150 часов:", optimize_hours(150, dict(base)))

def simulate_final(strategy):
    s = {"уровень": 1, "опыт": 0}
    plan = {f"Навык {i}": 0 for i in range(1, 6)}
    for _ in range(100):
        s["опыт"] += 3
        target = random.choice(list(plan)) if strategy == "random" else min(plan, key=plan.get)
        plan[target] = min(100, plan[target] + 1)
        while s["опыт"] >= xp_for_level(s["уровень"]):
            s["опыт"] -= xp_for_level(s["уровень"])
            s["уровень"] += 1
    return s["уровень"], sum(plan.values())

results = {"random": [], "smart": []}
for _ in range(1000):
    results["random"].append(simulate_final("random"))
    results["smart"].append(simulate_final("smart"))

plt.figure(figsize=(7, 4))
plt.hist([r[1] for r in results["random"]], color="0.75", label="случайно")
plt.hist([r[1] for r in results["smart"]], color="0.25", label="в отстающий навык")
plt.xlabel("Суммарный уровень навыков")
plt.ylabel("Число симуляций")
plt.legend()
plt.title("Сравнение стратегий обучения")
plt.show()

WEEK = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
SLOTS = ["8–10", "10–12", "12–14", "14–16", "16–18", "18–20"]
schedule = [[random.choice(["Учёба", "Свободно"]) for _ in SLOTS] for _ in WEEK]

def free_windows(matrix):
    return [(WEEK[d], SLOTS[t]) for d in range(len(matrix))
            for t in range(len(matrix[d])) if matrix[d][t] == "Свободно"]

print("Свободных окон:", len(free_windows(schedule)))
print("Первые окна:", free_windows(schedule)[:5])

df = pd.DataFrame([{"стратегия": name, "уровень": lvl, "навыки": sk}
                   for name, values in results.items() for lvl, sk in values])
df.to_csv("data/simulations.csv", index=False)
print(df.groupby("стратегия")[["уровень", "навыки"]].mean())
