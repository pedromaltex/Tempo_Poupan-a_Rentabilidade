import streamlit as st


def fmt_eur(value: float) -> str:
    return f"{round(value):,}".replace(",", ".") + " €"


def grow_fv(monthly: float, rate: float, years: int, initial: float = 0.0) -> float:
    value = initial
    monthly_rate = rate / 100 / 12
    for _ in range(years * 12):
        value = (value + monthly) * (1 + monthly_rate)
    return value


def grow_series(monthly: float, rate: float, years: int, initial: float = 0.0) -> list[float]:
    values = []
    value = initial
    monthly_rate = rate / 100 / 12

    for _year in range(1, years + 1):
        for _month in range(12):
            value = (value + monthly) * (1 + monthly_rate)
        values.append(round(value))

    return values


st.set_page_config(
    page_title="Simulação: Tempo no Investimento",
    layout="centered",
)

st.markdown(
    """
    <style>
    [data-testid="stAppViewContainer"] {
      background: radial-gradient(circle at top, #1a2027 0%, #0f141a 60%, #090d12 100%);
      color: #f1f5f9;
    }

    [data-testid="stHeader"] {
      background: transparent;
    }

    [data-testid="stMainBlockContainer"] {
      max-width: 980px;
      padding-top: 1.4rem;
      padding-bottom: 2rem;
    }

    [data-testid="stMetric"] {
      background: rgba(20, 28, 36, 0.9);
      border: 1px solid #2b3746;
      border-radius: 10px;
      padding: 0.7rem;
    }

    h1, h2, h3, h4, p, label, span {
      color: #f1f5f9 !important;
    }

    .stAlert {
      border-radius: 10px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("Impacto do tempo nos investimentos 📈")


tab1, tab2, tab3, tab4 = st.tabs(
    [
        "Colchão inicial 🛡️",
        "Começar cedo vs. rentabilidade 🚀",
        "Poupança vs. rentabilidade 💡",
        "Experimenta tu 🧪",
    ]
)


with tab1:
    st.caption("Vê como um colchão inicial acelera o percurso mesmo investindo o mesmo montante mensalmente.")

    col1, col2 = st.columns(2)
    with col1:
        mensal_2 = st.slider("Investimento mensal (€)", 50, 1000, 100, 10, key="t2_mensal")
        taxa_2 = st.slider("Rentabilidade anual (%)", 3.0, 12.0, 8.0, 0.5, key="t2_taxa")
    with col2:
        anos_2 = st.slider("Anos de investimento", 5, 40, 20, 1, key="t2_anos")
        inicial = st.slider("Colchão inicial (€)", 0, 50_000, 10_000, 500, key="t2_inicial")

    sem_colchao = grow_series(mensal_2, taxa_2, anos_2, 0)
    com_colchao = grow_series(mensal_2, taxa_2, anos_2, inicial)

    final_sem = sem_colchao[-1]
    final_com = com_colchao[-1]
    diff_2 = final_com - final_sem
    multiplicador = (diff_2 / inicial) if inicial > 0 else 0

    c1, c2, c3 = st.columns(3)
    c1.metric("Sem colchão", fmt_eur(final_sem), f"{fmt_eur(mensal_2 * 12 * anos_2)} investidos")
    c2.metric(
        f"Com colchão de {fmt_eur(inicial)} 🛡️",
        fmt_eur(final_com),
        "+capital inicial",
    )
    c3.metric("Multiplicador do colchão", f"{multiplicador:.1f}x", "cada € inicial")

    st.success(
        f"O colchão de {fmt_eur(inicial)} gerou uma diferença de {fmt_eur(diff_2)} ao fim de {anos_2} anos. 🎯"
    )

    chart_data = {
        "Sem colchao": sem_colchao,
        "Com colchao inicial": com_colchao,
    }
    st.line_chart(chart_data, height=320)




with tab2:
    st.caption("Maior rentabilidade nem sempre vence. Descobre o que realmente importa.")

    st.subheader("Investidor A — começa já (100€/mês)")

    m1 = 100
    t1 = st.slider("Rentabilidade anual A (%)", 3.0, 12.0, 8.0, 0.5, key="t3_t1")

    st.subheader("Investidor B — espera e investe melhor (100€/mês)")
    m2 = 100
    col1, col2, col3 = st.columns(3)

    with col1:
        t2 = st.slider("Rentabilidade anual B (%)", 3.0, 15.0, 12.0, 0.5, key="t3_t2")
    with col2:
        delay = st.slider("Anos de atraso do B", 1, 20, 10, 1, key="t3_delay")
    with col3:
        anos_3 = st.slider("Anos totais de carreira", 15, 45, 40, 1, key="t3_anos")

    serie_a_3 = grow_series(m1, t1, anos_3)
    serie_b_3 = [
        0 if year <= delay else round(grow_fv(m2, t2, year - delay))
        for year in range(1, anos_3 + 1)
    ]

    final_a_3 = serie_a_3[-1]
    final_b_3 = serie_b_3[-1]
    diff_3 = abs(final_a_3 - final_b_3)

    c1, c2, c3 = st.columns(3)
    c1.metric(
        f"Investidor A ({t1}%) 🚀",
        fmt_eur(final_a_3),
        f"{fmt_eur(m1 * 12 * anos_3)} investidos",
    )
    c2.metric(
        f"Investidor B ({t2}%) 💰",
        fmt_eur(final_b_3),
        f"{fmt_eur(m2 * 12 * (anos_3 - delay))} investidos",
    )
    c3.metric(
        "Diferença final",
        fmt_eur(diff_3),
        "A favor do tempo" if final_a_3 >= final_b_3 else "A favor da rentabilidade",
    )

    if final_a_3 >= final_b_3:
        st.warning(
            f"Mesmo com {t2}% de rentabilidade, começar {delay} anos depois não chegou para ultrapassar quem investiu a {t1}%. ⚠️"
        )
    else:
        st.success(
            "Neste cenário, a rentabilidade superior compensou o atraso. Experimenta aumentar os anos de atraso. 🎯"
        )

    chart_data = {
        "Investidor A (começou)": serie_a_3,
        "Investidor B (começou depois)": serie_b_3,
    }
    st.line_chart(chart_data, height=320)

with tab3:
    st.caption("Comparação: poupança maior vs. maior rentabilidade.")
    col1,col2,col3 = st.columns(3)
    with col1:
        anos = st.slider("Anos até reforma", 10, 45, 40, 1, key="t3_anos_poupanca")
    with col2:
        # Valores fixos pedidos pelo utilizador, mas permitir ajustar a rentabilidade
        m_alto = 500
        t_alto = st.slider("Rentabilidade anual - Poupa mais (500€/mês) (%)", 0.0, 10.0, 2.0, 0.1, key="t3_t_alto")
    with col3:
        m_baixo = 100
        t_baixo = st.slider("Rentabilidade anual - Poupa menos (100€/mês) (%)", 0.0, 20.0, 8.0, 0.1, key="t3_t_baixo")

    serie_alto = grow_series(m_alto, t_alto, anos)
    serie_baixo = grow_series(m_baixo, t_baixo, anos)

    invested_alto = m_alto * 12 * anos
    invested_baixo = m_baixo * 12 * anos

    final_alto = serie_alto[-1]
    final_baixo = serie_baixo[-1]
    diff = final_alto - final_baixo

    c1, c2, c3 = st.columns(3)
    c1.metric(f"Poupa mais: {m_alto}€/mês ({t_alto}%) 💪", fmt_eur(final_alto), f"{fmt_eur(invested_alto)} investidos")
    c2.metric(f"Poupa menos: {m_baixo}€/mês ({t_baixo}%) ✨", fmt_eur(final_baixo), f"{fmt_eur(invested_baixo)} investidos")
    c3.metric("Diferença final", fmt_eur(abs(diff)), "A favor de quem poupa mais" if diff > 0 else "A favor de quem tem maior rentabilidade")

    if diff > 0:
        st.success(f"Neste cenário, poupar mais vence: +{fmt_eur(diff)} após {anos} anos. 🎉")
    else:
        st.warning(f"Neste cenário, a maior rentabilidade vence: +{fmt_eur(-diff)} após {anos} anos. ⚠️")

    chart_data = {
        f"{m_alto}€/mês ({t_alto}%)": serie_alto,
        f"{m_baixo}€/mês ({t_baixo}%)": serie_baixo,
    }
    st.line_chart(chart_data, height=320)

with tab4:
    st.caption("Experimenta tu: coloca o montante que vais poupar, os anos até à reforma e a taxa de juro.")

    col0,col1,col2,col3 = st.columns(4)
    with col0:
        initial = st.number_input("Montante inicial (€)", min_value=0, value=0, step=10, format="%d")
    with col1:
        mensal_user = st.number_input("Montante mensal (€)", min_value=0, value=200, step=10, format="%d")
    with col2:
        anos_user = st.slider("Anos até reforma", 1, 60, 40, 1, key="exp_anos")
    with col3:
        taxa_user = st.slider("Taxa de juro anual (%)", 0.0, 20.0, 5.0, 0.1, key="exp_taxa")

    final_user = grow_fv(mensal_user, taxa_user, anos_user, initial)
    invested_user = initial + (mensal_user * 12 * anos_user)
    earnings_user = final_user - invested_user

    col_a, col_b = st.columns(2)
    col_a.metric("Total na reforma 💰", fmt_eur(final_user), f"após {anos_user} anos")
    col_b.metric("Total investido", fmt_eur(invested_user), "capital aportado")

    col_c, col_d = st.columns(2)
    col_c.metric("Ganho em juros 📊", fmt_eur(earnings_user), f"+{((earnings_user / invested_user * 100) if invested_user > 0 else 0):.1f}%")
    col_d.metric("Rentabilidade média", f"{taxa_user}%", "taxa de juro anual")

    st.write(f"Taxa anual: {taxa_user}% — Montante mensal: {mensal_user}€")

    portfolio_series = grow_series(mensal_user, taxa_user, anos_user, initial)
    invested_series = [initial + (mensal_user * 12 * year) for year in range(1, anos_user + 1)]
    chart_data = {
        f"Portfólio ({mensal_user}€/mês, {taxa_user}% a.a.)": portfolio_series,
        "Capital investido": invested_series,
    }
    st.line_chart(chart_data, height=320)
    
from aux_functions import footer
footer()