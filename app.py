import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st
from scipy import stats


st.title("Dashboard Life Expectancy Data")
@st.cache_data
def cargar_datos():
    datos = pd.read_csv("Life Expectancy Data.csv", sep=";", decimal=".")
    datos.columns = datos.columns.str.strip()
    datos["Life expectancy"] = pd.to_numeric(datos["Life expectancy"], errors="coerce")
    return datos
datos = cargar_datos()

with st.sidebar:
    st.header("Filtros")

    opciones_status = sorted(datos["Status"].dropna().unique())
    status_elegidos = st.multiselect(
        "Status",
        options=opciones_status,
        default=opciones_status,
    )

    le_total = datos["Life expectancy"].dropna()
    min_le = float(le_total.min())
    max_le = float(le_total.max())

    rango_le = st.slider(
        "Life Expectancy",
        min_value=min_le,
        max_value=max_le,
        value=(min_le, max_le),
    )

status_activos = status_elegidos if len(status_elegidos) > 0 else opciones_status

dff = datos[
    datos["Status"].isin(status_activos)
    & datos["Life expectancy"].between(rango_le[0], rango_le[1])
].copy()

# Métricas sobre el subconjunto filtrado (dff)
le_sel = dff["Life expectancy"].dropna()

c1, c2, c3 = st.columns(3)
c1.metric("Registros", len(dff), delta=f"{len(dff) - len(datos)} vs. {len(datos)}")
c2.metric(
    "Valor medio",
    f"{le_sel.mean():.1f}" if not le_sel.empty else "N/A",
    delta=f"{le_sel.mean() - 69.22:+.1f} vs. ref. (69.2)" if not le_sel.empty else None,
)
c3.metric(
    "Desviación estándar",
    f"{le_sel.std():.1f}" if len(le_sel) > 1 else "N/A",
    delta=f"{le_sel.std() - 9.52:+.1f} vs. ref. (9.5)" if len(le_sel) > 1 else None,
)


st.dataframe(dff, use_container_width=True)
st.write(len(dff))



tab1, tab2, tab3, tab4 = st.tabs([
    "Exploración de datos",
    "Visualizaciones",
    "Validación estadística",
    "Hallazgos",
])

with tab1:
    st.subheader("Métricas del subconjunto filtrado")
    le_sel = pd.to_numeric(dff["Life expectancy"], errors="coerce").dropna()

    c1, c2, c3 = st.columns(3)
    c1.metric("Registros", len(dff), delta=f"{len(dff) - 2938} vs. 2,938")
    c2.metric(
        "Valor medio",
        f"{le_sel.mean():.1f}" if not le_sel.empty else "N/A",
        delta=f"{le_sel.mean() - 69.22:+.1f} vs. ref. (69.2)" if not le_sel.empty else None,
    )
    c3.metric(
        "Desviación estándar",
        f"{le_sel.std():.1f}" if len(le_sel) > 1 else "N/A",
        delta=f"{le_sel.std() - 9.52:+.1f} vs. ref. (9.5)" if len(le_sel) > 1 else None,
    )

    st.subheader("Datos filtrados")
    st.dataframe(dff, use_container_width=True)

    st.subheader("Resumen de esperanza de vida por Status")
    dff_num = dff.copy()
    dff_num["Life expectancy"] = pd.to_numeric(dff_num["Life expectancy"], errors="coerce")
    resumen_status = dff_num.groupby("Status", dropna=False)["Life expectancy"].describe()
    st.dataframe(resumen_status, use_container_width=True)

with tab2:
    st.subheader("Visualizaciones interactivas")
    if dff.empty:
        st.warning("No hay datos disponibles para mostrar gráficos con los filtros actuales.")
    else:
        # 1. Frecuencia por país (Top 10)
        top_paises = dff["Country"].dropna().value_counts().head(10)
        fig1, ax1 = plt.subplots(figsize=(8, 4))
        sns.barplot(x=top_paises.values, y=top_paises.index, ax=ax1, palette="viridis")
        ax1.set_title("Top 10 países según registros filtrados")
        ax1.set_xlabel("Cantidad de registros")
        ax1.set_ylabel("País")
        plt.tight_layout()
        st.pyplot(fig1)
        plt.close(fig1)

        # 2. Boxplot de GDP
        gdp_serie = pd.to_numeric(dff["GDP"], errors="coerce").dropna()
        if not gdp_serie.empty:
            fig2, ax2 = plt.subplots(figsize=(8, 3.5))
            sns.boxplot(x=gdp_serie, ax=ax2, color="skyblue")
            ax2.set_title("Distribución y valores atípicos de GDP")
            ax2.set_xlabel("GDP")
            plt.tight_layout()
            st.pyplot(fig2)
            plt.close(fig2)

        # 3. Proporción por Status o Top 5 países
        status_counts = dff["Status"].dropna().value_counts()
        fig3, ax3 = plt.subplots(figsize=(6, 4))
        if len(status_counts) > 1:
            ax3.pie(status_counts.values, labels=status_counts.index, autopct="%1.1f%%", startangle=90)
            ax3.set_title("Proporción de registros según Status")
        else:
            top_prop = dff["Country"].dropna().value_counts().head(5)
            ax3.pie(top_prop.values, labels=top_prop.index, autopct="%1.1f%%", startangle=90)
            ax3.set_title("Proporción en los 5 países con más registros")
        plt.tight_layout()
        st.pyplot(fig3)
        plt.close(fig3)

with tab3:
    st.subheader("Validación estadística")
    st.caption(
        "Comparación de la esperanza de vida promedio entre países clasificados como "
        "Developed y Developing usando una prueba t de Student para muestras independientes."
    )

    le_dev = pd.to_numeric(
        datos.loc[datos["Status"] == "Developed", "Life expectancy"],
        errors="coerce",
    ).dropna()
    le_devg = pd.to_numeric(
        datos.loc[datos["Status"] == "Developing", "Life expectancy"],
        errors="coerce",
    ).dropna()

    if len(le_dev) > 1 and len(le_devg) > 1:
        t_stat, p_val = stats.ttest_ind(le_dev, le_devg, equal_var=False)
        dif_medias = le_dev.mean() - le_devg.mean()

        m1, m2, m3 = st.columns(3)
        m1.metric("Media Developed", f"{le_dev.mean():.1f} años")
        m2.metric("Media Developing", f"{le_devg.mean():.1f} años")
        m3.metric("Diferencia promedio", f"+{dif_medias:.1f} años")

        st.markdown("### Interpretación en lenguaje claro")
        if p_val < 0.05:
            st.success(
                f"Los países catalogados como **Developed** registran en promedio **{le_dev.mean():.1f} años** "
                f"de esperanza de vida, frente a **{le_devg.mean():.1f} años** en los países **Developing** "
                f"(una brecha cercana a **{dif_medias:.1f} años**). Esta diferencia es consistente y no "
                f"parece deberse simplemente a la casualidad en los datos."
            )
        else:
            st.info(
                f"Con los datos disponibles, la diferencia promedio entre **Developed** ({le_dev.mean():.1f} años) "
                f"y **Developing** ({le_devg.mean():.1f} años) no resulta lo bastante marcada como para "
                f"descartar que se deba a la variación normal de la muestra."
            )

        with st.expander("Ver detalle técnico de la prueba"):
            st.write(f"- Estadístico t: `{t_stat:.4f}`")
            st.write(f"- Valor p (p-value): `{'< 0.0001' if p_val < 0.0001 else f'{p_val:.4f}'}`")
            st.write(f"- Registros válidos en Developed: `{len(le_dev)}` | en Developing: `{len(le_devg)}`")
    else:
        st.warning("No hay suficientes registros válidos para ejecutar la prueba estadística.")
        
with tab4:
    st.subheader("Hallazgos clave para audiencia no técnica")
    st.write(
        """
        #### ¿Qué analicé?
Revisé la información de esperanza de vida y desarrollo usando datos ya depurados, equilibrando las escalas de distintas variables para compararlas de forma justa, 
resumiendo los patrones principales del conjunto de datos y analizando cada gráfico con información tratada para cumplir los objetivos del estudio.

#### ¿Qué encontré?
Encontré diferencias claras en la variabilidad y magnitud de variables como la esperanza de vida
y el nivel económico (*GDP*): la esperanza de vida se mueve en un rango más acotado,
mientras que el ingreso económico presenta saltos muy amplios entre países. Además,
se observan dinámicas propias en las condiciones de salud y una menor expectativa de vida en los adultos en ciertos contextos.

#### ¿Qué significa?
Significa que no podemos leer todos los indicadores bajo la misma regla ni mirar solo promedios generales, 
porque las diferencias de escala y las condiciones particulares de cada grupo o etapa de vida influyen en los resultados.
También implica que los datos faltantes no son un detalle menor: si existen vacíos relevantes y no se consideran, pueden distorsionar la lectura real del panorama.

#### ¿Qué se recomendaría?
En salud pública, conviene usar estos hallazgos como guía para orientar dónde enfocar acciones, recursos y programas de prevención, especialmente en los grupos con mayor rezago. Al mismo tiempo, se recomienda revisar y documentar con cuidado los valores faltantes antes de tomar decisiones importantes, evitando conclusiones apresuradas cuando falte información clave.
"""
    )
