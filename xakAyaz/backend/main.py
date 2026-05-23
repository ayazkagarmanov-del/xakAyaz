from fastapi import FastAPI
import json

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "Backend работает"
    }


@app.post("/find_regions")
def find_regions(data: dict):

    with open("regions.json", "r", encoding="utf-8") as file:
        regions = json.load(file)

    for region in regions:

        score = 0

        # -------------------------
        # инфраструктура
        # -------------------------

        if region.get("gas"):
            score += 15

        if data.get("railway") == "Да" and region.get("railway"):
            score += 20

        if data.get("railway") == "Нет":
            score += 5

        # -------------------------
        # электричество
        # -------------------------

        electricity = region.get("electricity_cost", 10)

        if electricity < 5.5:
            score += 20
        elif electricity < 6.5:
            score += 10

        # -------------------------
        # экология
        # -------------------------

        env = region.get("environment_score", 5)

        if data.get("style") == "Экодизайн":
            score += env * 4
        else:
            score += env * 2

        # -------------------------
        # льготы
        # -------------------------

        if region.get("benefits"):
            score += 15

        # -------------------------
        # зарплаты
        # -------------------------

        salary = region.get("salary", 70000)

        # маленький бюджет → нужны дешёвые регионы
        if data.get("budget", 100) < 80:

            if salary < 60000:
                score += 25

            elif salary < 70000:
                score += 10

        # большой бюджет → можно дорогие регионы
        else:

            if salary > 70000:
                score += 10

        # -------------------------
        # сотрудники
        # -------------------------

        employees = data.get("employees", 50)

        # крупное производство
        if employees > 120:

            if region.get("railway"):
                score += 20

            if region.get("gas"):
                score += 10

        # -------------------------
        # благоустройство
        # -------------------------

        beautification = data.get("beautification", [])

        if "Пруд" in beautification:
            score += env * 2

        if "Тропа здоровья" in beautification:
            score += env * 2

        # -------------------------
        # жильё
        # -------------------------

        housing = data.get("housing")

        if housing == "70%":

            if salary < 65000:
                score += 15

        # -------------------------
        # спорт
        # -------------------------

        sport = data.get("sport", [])

        if len(sport) >= 3:
            score += 10

        # -------------------------
        # итог
        # -------------------------

        region["score"] = score

        # -------------------------
        # аналитика
        # -------------------------

        pros = []

        if region.get("gas"):
            pros.append("развитая газовая инфраструктура")

        if region.get("railway"):
            pros.append("наличие железнодорожной логистики")

        if region.get("benefits"):
            pros.append("налоговые льготы для инвесторов")

        if env >= 8:
            pros.append("высокие экологические показатели")

        if electricity < 5.5:
            pros.append("низкая стоимость электроэнергии")

        region["analysis"] = (
            f"Регион {region['name']} подходит для проекта благодаря: "
            + ", ".join(pros)
            + "."
        )

    # сортировка
    sorted_regions = sorted(
        regions,
        key=lambda x: x["score"],
        reverse=True
    )

    return {
        "regions": sorted_regions[:3]
    }