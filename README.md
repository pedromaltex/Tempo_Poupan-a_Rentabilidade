# Simulador de Investimento no Tempo 📈

Aplicação em Streamlit para explorar, de forma simples e visual, o impacto do tempo, da taxa de rentabilidade e do montante mensal investido no património acumulado.

O foco desta versão é o ficheiro [simulacao.py](simulacao.py).

## O que a aplicação faz

A aplicação apresenta 4 cenários interativos, cada um pensado para responder a uma pergunta prática:

1. **Colchão inicial** — como um montante inicial acelera o crescimento.
2. **Começar cedo vs. maior rentabilidade** — o que compensa mais: tempo ou taxa?
3. **Poupar mais vs. rentabilidade maior** — comparar disciplina vs. performance.
4. **Simulação personalizada** — define o teu `montante inicial`, `aporte mensal`, `anos` e `taxa`.

Em todos os cenários, os cálculos assumem:

- Aporte mensal constante
- Capitalização mensal dos juros
- Conversão da taxa anual para taxa mensal

## Lógica de cálculo

As funções principais em [simulacao.py](simulacao.py) são:

- `grow_fv(monthly, rate, years, initial)`: calcula o valor final acumulado.
- `grow_series(monthly, rate, years, initial)`: devolve a evolução anual da carteira (lista de valores por ano).

Fórmula aplicada mês a mês:

```
valor = (valor + aporte_mensal) * (1 + taxa_mensal)
```

onde `taxa_mensal = taxa_anual / 100 / 12`.

## Interface e visualização

- Layout com abas (`st.tabs`) para separar cenários.
- Métricas resumidas com `st.metric` para visualizar resultados-chave.
- Gráficos de evolução com `st.line_chart`.
- Estilização leve via CSS embutido no próprio `simulacao.py`.
- Rodapé reutilizável em [aux_functions.py](aux_functions.py).

## Requisitos

Instale as dependências listadas em [requirements.txt](requirements.txt):

- `streamlit`
- `numpy`
- `plotly`
- `yfinance`
- `pandas`
- `matplotlib`

Nota: o `simulacao.py` usa diretamente `streamlit` e o helper do rodapé; as restantes bibliotecas podem ser úteis para outros scripts no repositório.

## Como executar

1. Instalar dependências:

```bash
pip install -r requirements.txt
```

2. Iniciar a aplicação:

```bash
streamlit run simulacao.py
```

3. Abrir no browser o endereço mostrado pelo Streamlit (normalmente `http://localhost:8501`).

## Exemplos rápidos

- Exemplo 1 — começar já: `aporte=100€/mês`, `taxa=8%`, `anos=40` → ver evolução anual e total acumulado.
- Exemplo 2 — impacto do colchão: adicionar `10.000€` iniciais e comparar com `0€`.

Experimente combinar valores para ver o efeito de cada variável.

## Aviso

Ferramenta educativa. Este material não constitui aconselhamento financeiro profissional.

## Contribuições

Se quiseres melhorar o conteúdo, adicionar capturas de ecrã ou exemplos fixos, abre um PR ou pede-me para incluir esses elementos.
