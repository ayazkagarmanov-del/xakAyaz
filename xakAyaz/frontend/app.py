import streamlit as st
import requests
import folium
from streamlit_folium import st_folium

def fake_analysis(region_name):
    return f"""
📊 Аналитика региона: {region_name}

✔ Развитая промышленная база  
✔ Логистика соответствует требованиям  
✔ Есть потенциал роста  
✔ Подходит для производства сэндвич-панелей  
"""
st.title("🏭 Подбор региона для завода сэндвич-панелей")

# ---------------------------
# 1. Производство
# ---------------------------

production_volume = st.slider(
    "Объем выпуска (тыс. м²/год)",
    100, 1000
)

employees = st.slider(
    "Количество сотрудников",
    10, 200
)

budget = st.slider(
    "Бюджет (млн руб)",
    10, 300
)

# ---------------------------
# 2. Логистика
# ---------------------------

railway = st.selectbox(
    "Нужна ж/д ветка?",
    ["Да", "Нет"]
)

max_distance = st.slider(
    "Макс. расстояние до трассы (км)",
    1, 100
)

# ---------------------------
# 3. Архитектура
# ---------------------------

style = st.selectbox(
    "Архитектурный стиль",
    [
        "Аутентичность региону",
        "Техно-стиль",
        "Экодизайн"
    ]
)

beautification = st.multiselect(
    "Благоустройство",
    [
        "Аллея",
        "Сквер с фонтаном",
        "Беседки",
        "Сцена",
        "Тропа здоровья",
        "Пруд",
        "Арт-объект"
    ]
)

# ---------------------------
# 4. Социальные параметры
# ---------------------------

housing = st.selectbox(
    "Жильё для сотрудников",
    ["0%", "30%", "50%", "70%"]
)

kindergarten = st.selectbox(
    "Детский сад (мест на 100 сотрудников)",
    [0, 15, 30, 50]
)

sport = st.multiselect(
    "Спортивная инфраструктура",
    [
        "Уличные тренажёры",
        "Стадион",
        "Бассейн",
        "Спортзал",
        "Хоккейная коробка"
    ]
)

# ---------------------------
# session state
# ---------------------------
if "result" not in st.session_state:
    st.session_state.result = None


# ---------------------------
# КНОПКА
# ---------------------------
clicked = st.button("🔍 Найти лучшие регионы")

if clicked:

    payload = {
        "production_volume": production_volume,
        "employees": employees,
        "budget": budget,
        "railway": railway,
        "max_distance": max_distance,
        "style": style,
        "beautification": beautification,
        "housing": housing,
        "kindergarten": kindergarten,
        "sport": sport
    }

    try:
        response = requests.post(
            "http://127.0.0.1:8000/find_regions",
            json=payload
        )

        st.session_state.result = response.json()

    except Exception as e:
        st.error("Ошибка backend")
        st.write(e)


# ---------------------------
# RESULT
# ---------------------------
result = st.session_state.result


# ---------------------------
# ЕСЛИ ЕСТЬ РЕЗУЛЬТАТ
# ---------------------------
if result:

    st.subheader("🏆 ТОП-3 региона")

    for r in result["regions"]:

        st.markdown(f"## 📍 {r['name']}")
        st.write(f"⭐ Score: {r['score']}")

        if r.get("gas"):
            st.write("✔ Газ")

        if r.get("railway"):
            st.write("✔ Ж/д")

        if r.get("benefits"):
            st.write("✔ Льготы")

        st.write(fake_analysis(r["name"]))

        st.divider()


    # ---------------------------
    # КАРТА
    # ---------------------------
    st.subheader("🗺️ Карта")

    m = folium.Map(location=[55, 50], zoom_start=4)

    coords = {
        "Татарстан": [55.7963, 49.1088],
        "Калуга": [54.5136, 36.2612],
        "Новосибирск": [55.0084, 82.9357],
        "Башкортостан": [54.7348, 55.9579],
        "Свердловская область": [56.8431, 60.6454],
        "Челябинская область": [55.1644, 61.4368],
        "Краснодарский край": [45.0355, 38.9753],
        "Ростовская область": [47.2357, 39.7015],
        "Самарская область": [53.1959, 50.1002],
        "Ленинградская область": [59.9311, 30.3609],
        "Московская область": [55.5042, 38.0354],
        "Пермский край": [58.0105, 56.2502],
        "Омская область": [54.9885, 73.3242],
        "Тюменская область": [57.1530, 65.5343],
        "Белгородская область": [50.5977, 36.5858]
    }

    for r in result["regions"]:

        name = r["name"]

        if name in coords:

            folium.Marker(
                coords[name],
                popup=f"{name} | Score: {r['score']}"
            ).add_to(m)

    st_folium(
        m,
        width=700,
        height=500,
        key="folium_map"
    )