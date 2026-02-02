import streamlit as st
import pandas as pd

if "historial" not in st.session_state:
    st.session_state.historial = pd.DataFrame(
        columns=[
            "Ingreso Mensual",
            "Gasto Mensual",
            "Ahorro Mensual",
            "Meta de Ahorro",
            "Meses",
            "Ahorro Total",
            "Resultado"
        ]
    )

def registrar_escenario(ingreso, gasto, meta, meses):
    ahorro_mensual = ingreso - gasto
    ahorro_total = ahorro_mensual * meses

    if ahorro_mensual <= 0:
        resultado = "Estás gastando más de lo que ingresas"
    elif ahorro_total >= meta:
        resultado = "¡Felicidades! Puedes alcanzar tu meta"
    else:
        resultado = "No alcanzas la meta con estos valores"

    nueva_fila = {
        "Ingreso Mensual": ingreso,
        "Gasto Mensual": gasto,
        "Ahorro Mensual": ahorro_mensual,
        "Meta de Ahorro": meta,
        "Meses": meses,
        "Ahorro Total": ahorro_total,
        "Resultado": resultado
    }

    st.session_state.historial = pd.concat(
        [st.session_state.historial, pd.DataFrame([nueva_fila])],
        ignore_index=True
    )

    return ahorro_mensual, ahorro_total, resultado
    
st.title("Calculadora de Ahorro")

with st.form("form_ahorro"):
    ingreso = st.number_input(
        "Ingreso mensual",
        min_value=0.0,
        step=100.0
    )
    gasto = st.number_input(
        "Gasto mensual",
        min_value=0.0,
        step=100.0
    )
    meta = st.number_input(
        "Meta de ahorro",
        min_value=0.0,
        step=500.0
    )
    meses = st.number_input(
        "Plazo en meses",
        min_value=1,
        step=1
    )

    calcular_btn = st.form_submit_button("Calcular")

if calcular_btn:
    if ingreso == 0 or meta == 0:
        st.warning("Por favor ingrese valores válidos mayores a cero")
    else:
        ahorro_mensual, ahorro_total, resultado = registrar_escenario(
            ingreso, gasto, meta, meses
        )

        st.subheader("Resultado del análisis")

        st.write(f"**Ahorro mensual:** ${ahorro_mensual:,.0f}")
        st.write(f"**Ahorro total en {meses} meses:** ${ahorro_total:,.0f}")

        if ahorro_mensual <= 0:
            st.error("Estás gastando más de lo que ingresas. Revisa tus gastos.")
        elif ahorro_total >= meta:
            st.success("Tu meta es posible")
        else:
            st.info(
                "Con estos valores no alcanzas la meta. "
                "Podrías reducir gastos, aumentar ingresos o extender el plazo."
            )

st.subheader("Planes registrados")
st.dataframe(st.session_state.historial, use_container_width=True)
