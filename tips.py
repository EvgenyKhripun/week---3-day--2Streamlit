import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import io

st.title("Исследование факторов, влияющих на размер чаевых в ресторанах")
st.sidebar.header("Настройки данных")

# --- Выбор источника данных ---
data_source = st.sidebar.radio(
    "Выберите источник данных:",
    ("Использовать tips.csv", "Загрузить CSV файл")
)

df = None

if data_source == "Использовать tips.csv":
    df = pd.read_csv("tips.csv")
    data = pd.date_range("2023-01-01", "2023-01-31")
    df["time_order"] = np.random.choice(data, size=len(df))
    st.success("Загружен датасет tips.csv")

else:
    example_df = pd.read_csv("tips.csv").head(1)
    example_df["time_order"] = np.random.choice(pd.date_range("2023-01-01", "2023-01-31"), size=1)
    st.subheader("Пример формата файла загрузки")
    st.dataframe(example_df)

    uploaded_file = st.sidebar.file_uploader("Загрузка CSV", type=["csv"])
    if uploaded_file:
        df = pd.read_csv(uploaded_file)

        # Проверка обязательных колонок
        required_columns = ['total_bill', 'tip', 'sex', 'smoker', 'day', 'time', 'size', 'time_order']
        if all(col in df.columns for col in required_columns):
            st.success("Все необходимые колонки на месте ✅")
        else:
            missing = [col for col in required_columns if col not in df.columns]
            st.error(f"Отсутствуют обязательные колонки: {missing}")
            df = None

# --- Построение графиков и кнопки скачивания ---
if df is not None:
    st.subheader("Графики")

    # --- График 1: Scatter plot ---
    g = sns.relplot(
        data=df,
        x="total_bill",
        y="tip",
        hue="sex",
        style="smoker",
        size="size",
        sizes=(40, 200),
        alpha=0.7,
        height=6,
        aspect=1.3,
        palette="Set2"
    )
    g.fig.suptitle("Суммарный чек / Чаевые", fontsize=16)
    g.set_xlabels("Суммарный чек в день")
    g.set_ylabels("Суммарное количество чаевых")
    st.pyplot(g.fig)

    # --- График 2: FacetGrid ---
    g2 = sns.FacetGrid(df, col="sex", height=5, aspect=1, palette="Set2")
    g2.map_dataframe(sns.scatterplot, x="total_bill", y="tip", hue="smoker", s=50, alpha=0.7, palette="Set2")
    g2.add_legend()
    g2.set_axis_labels("Сумма счета ($)", "Чаевые ($)")
    g2.fig.suptitle("Связь счета и чаевых для мужчин и женщин, по курящим/некурящим", fontsize=16, y=1.02)
    st.pyplot(g2.fig)

    # --- График 3: Bar plot ---
    plt.figure(figsize=(5,4))
    sns.barplot(data=df, x="time", y="tip", palette="Set2", ci=None)
    plt.title("Средние чаевые по времени посещения", fontsize=14, fontweight="bold")
    plt.xlabel("Время")
    plt.ylabel("Чаевые ($)")
    st.pyplot(plt.gcf())

    # --- Сохраняем графики в буферы для скачивания ---
    buf1 = io.BytesIO()
    g.fig.savefig(buf1, format="png")
    buf1.seek(0)

    buf2 = io.BytesIO()
    g2.fig.savefig(buf2, format="png")
    buf2.seek(0)

    buf3 = io.BytesIO()
    plt.savefig(buf3, format="png")
    buf3.seek(0)

    # --- Кнопки скачивания на боковой панели ---
    st.sidebar.download_button(
        label="Скачать Scatter plot",
        data=buf1,
        file_name="scatter_plot.png",
        mime="image/png"
    )

    st.sidebar.download_button(
        label="Скачать FacetGrid",
        data=buf2,
        file_name="facetgrid_plot.png",
        mime="image/png"
    )

    st.sidebar.download_button(
        label="Скачать Bar plot",
        data=buf3,
        file_name="bar_plot.png",
        mime="image/png"
    )

else:
    st.warning("Пожалуйста, загрузите корректный CSV файл или выберите tips.csv")
