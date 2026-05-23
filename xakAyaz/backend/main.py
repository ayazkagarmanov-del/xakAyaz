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
        pros = []

        # =====================================
        # ДАННЫЕ ИЗ ФОРМЫ
        # =====================================

        production = data.get("production_volume", 300)
        employees = data.get("employees", 50)
        budget = data.get("budget", 100)
        railway_need = data.get("railway")
        max_distance = data.get("max_distance", 50)
        style = data.get("style")
        beautification = data.get("beautification", [])
        housing = data.get("housing")
        kindergarten = data.get("kindergarten", 0)
        sport = data.get("sport", [])

        # =====================================
        # ДАННЫЕ РЕГИОНА
        # =====================================

        electricity = region.get("electricity_cost", 10)
        gas = region.get("gas", False)
        railway = region.get("railway", False)
        salary = region.get("salary", 70000)
        benefits = region.get("benefits", False)
        env = region.get("environment_score", 5)

        # =====================================
        # ОБЪЕМ ПРОИЗВОДСТВА
        # =====================================

        if production <= 300:

            if salary < 60000:
                score += 20
                pros.append("низкая стоимость рабочей силы")

            if electricity < 6:
                score += 10
                pros.append("доступная электроэнергия")

        elif production <= 700:

            if gas:
                score += 15
                pros.append("развитая газовая инфраструктура")

            if railway:
                score += 15
                pros.append("развитая логистика")

        else:

            if railway:
                score += 30
                pros.append("подходит для крупного производства")

            if gas:
                score += 20

            if benefits:
                score += 20
                pros.append("налоговые льготы")

            if electricity < 6:
                score += 20

        # =====================================
        # СОТРУДНИКИ
        # =====================================

        if employees > 120:

            if railway:
                score += 15

            if gas:
                score += 10

            if salary < 70000:
                score += 15
                pros.append("достаточный кадровый потенциал")

        else:

            if salary < 60000:
                score += 10

        # =====================================
        # БЮДЖЕТ
        # =====================================

        if budget < 80:

            if salary < 60000:
                score += 20

            if electricity < 6:
                score += 15

        elif budget > 200:

            if benefits:
                score += 15

            if railway:
                score += 10

        # =====================================
        # Ж/Д
        # =====================================

        if railway_need == "Да":

            if railway:
                score += 25
                pros.append("есть железнодорожная инфраструктура")

            else:
                score -= 20

        # =====================================
        # РАССТОЯНИЕ ДО ТРАССЫ
        # =====================================

        if max_distance <= 20:

            if railway:
                score += 10

        # =====================================
        # АРХИТЕКТУРНЫЙ СТИЛЬ
        # =====================================

        if style == "Экодизайн":

            score += env * 4

            if env >= 8:
                pros.append("высокие экологические показатели")

        elif style == "Техно-стиль":

            if railway:
                score += 10

            if gas:
                score += 10

        elif style == "Аутентичность региону":

            score += env * 2

        # =====================================
        # БЛАГОУСТРОЙСТВО
        # =====================================

        if "Пруд" in beautification:
            score += env * 2

        if "Тропа здоровья" in beautification:
            score += env * 2

        if "Сквер с фонтаном" in beautification:
            score += 5

        if len(beautification) >= 4:
            score += 10
            pros.append("подходит для комфортной городской среды")

        # =====================================
        # ЖИЛЬЁ
        # =====================================

        if housing == "70%":

            if salary < 65000:
                score += 15
                pros.append("подходит для развития корпоративного жилья")

        elif housing == "50%":
            score += 10

        # =====================================
        # ДЕТСКИЙ САД
        # =====================================

        if kindergarten >= 30:

            score += 10
            pros.append("возможность развития социальной инфраструктуры")

        # =====================================
        # СПОРТ
        # =====================================

        if len(sport) >= 3:

            score += 10
            pros.append("подходит для развития спортивной инфраструктуры")

        if "Бассейн" in sport:
            score += 5

        if "Стадион" in sport:
            score += 5

        # =====================================
        # БАЗОВЫЕ ПЛЮСЫ РЕГИОНА
        # =====================================

        if benefits:
            pros.append("инвестиционные льготы")

        if electricity < 5.5:
            pros.append("низкие энергозатраты")

        # =====================================
        # ИТОГ
        # =====================================

        region["score"] = score

        region["analysis"] = (
            f"Регион {region['name']} рекомендуется благодаря следующим факторам: "
            + ", ".join(set(pros))
            + "."
        )

    # =====================================
    # СОРТИРОВКА
    # =====================================

    sorted_regions = sorted(
        regions,
        key=lambda x: x["score"],
        reverse=True
    )

    return {
        "regions": sorted_regions[:3]
    }