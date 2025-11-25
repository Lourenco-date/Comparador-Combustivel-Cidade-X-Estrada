

# Importações de bibliotecas
import streamlit as st   # Biblioteca para criar a interface web interativa
import pandas as pd      # Biblioteca para trabalhar com tabelas (DataFrames)

# ------------------------------------------------------------
# Título principal
# ------------------------------------------------------------
st.title("Comparador de Consumo: Cidade x Estrada")  
# Mostra o título principal na página do app

# ------------------------------------------------------------
# Entrada: quantidade de carros
# ------------------------------------------------------------
qtd_carros = st.number_input(
    "Quantos carros deseja comparar?",  # Texto explicativo
    min_value=1,                        # Valor mínimo permitido
    max_value=20,                       # Valor máximo permitido
    value=5,                            # Valor padrão inicial
    step=1                               # Incremento/decremento ao clicar nas setinhas
)
st.write("---")  # Linha separadora para organizar a interface visualmente

# ------------------------------------------------------------
# Entrada: distâncias e preço do combustível
# ------------------------------------------------------------
distancia_cidade = st.number_input("Digite a distância que irá percorrer na cidade (km):")
distancia_estrada = st.number_input("Digite a distância que irá percorrer na estrada (km):")
preco_combustivel = st.number_input("Digite o preço do combustível (R$):")
# Esses inputs permitem ao usuário definir quanto vai percorrer e o preço do combustível

st.write("---")  # Linha divisória

# ------------------------------------------------------------
# Entrada das informações de cada carro
# ------------------------------------------------------------
st.subheader("Informações dos Carros")  # Subtítulo para separar visualmente

# Listas vazias que irão armazenar os valores digitados pelo usuário
modelos = []           # Nomes dos carros
consumos_cidade = []   # Consumo na cidade (km/l)
consumos_estrada = []  # Consumo na estrada (km/l)

# Cabeçalhos das colunas
col1, col2, col3 = st.columns(3)
with col1:
    st.write("### Modelo")               # Cabeçalho coluna 1
with col2:
    st.write("### Consumo Cidade (km/l)")  # Cabeçalho coluna 2
with col3:
    st.write("### Consumo Estrada (km/l)") # Cabeçalho coluna 3

# Loop para criar os inputs de cada carro dinamicamente
for i in range(qtd_carros):                # Repete o processo para cada carro
    col1, col2, col3 = st.columns(3)      # Cria 3 colunas para cada linha

    # Coluna 1 → modelo
    with col1:
        modelo = st.text_input(f"Carro {i+1}", key=f"modelo_{i}")  
        # key garante que cada input é único para o Streamlit

    # Coluna 2 → consumo na cidade
    with col2:
        consumo_c = st.number_input(
            f"Consumo Cidade {i+1} (km/l)", 
            min_value=0.1,  # Evita zero ou valores negativos
            key=f"cidade_{i}"
        )

    # Coluna 3 → consumo na estrada
    with col3:
        consumo_e = st.number_input(
            f"Consumo Estrada {i+1} (km/l)", 
            min_value=0.1,
            key=f"estrada_{i}"
        )

    # Adiciona os valores digitados nas listas correspondentes
    modelos.append(modelo)
    consumos_cidade.append(consumo_c)
    consumos_estrada.append(consumo_e)

# ------------------------------------------------------------
# Processamento: cálculo de gastos
# ------------------------------------------------------------
# Só calcula se todas as entradas forem válidas
if (distancia_cidade > 0 and distancia_estrada > 0 and preco_combustivel > 0 and 
    all(modelos) and all(c > 0 for c in consumos_cidade) and all(e > 0 for e in consumos_estrada)):

    # Listas para armazenar o gasto de cada carro
    gastos_cidade = []
    gastos_estrada = []

    # Calcula o gasto em litros e em reais
    for c, e in zip(consumos_cidade, consumos_estrada):  # zip junta duas listas
        gasto_c = (distancia_cidade / c) * preco_combustivel   # Gasto na cidade
        gasto_e = (distancia_estrada / e) * preco_combustivel  # Gasto na estrada
        gastos_cidade.append(gasto_c)
        gastos_estrada.append(gasto_e)

    # --------------------------------------------------------
    # Criação do DataFrame (tabela)
    # --------------------------------------------------------
    df = pd.DataFrame({
        "Modelo": modelos,
        "Consumo Cidade (km/l)": consumos_cidade,
        "Consumo Estrada (km/l)": consumos_estrada,
        "Gasto Cidade (R$)": gastos_cidade,
        "Gasto Estrada (R$)": gastos_estrada
    })

    # Cria uma coluna extra com o gasto total (cidade + estrada)
    df["Gasto Total (R$)"] = df["Gasto Cidade (R$)"] + df["Gasto Estrada (R$)"]

    # Ordena do carro mais econômico para o mais caro (gasto total)
    df_ordenado = df.sort_values(by="Gasto Total (R$)", ascending=True).reset_index(drop=True)

    # --------------------------------------------------------
    # Exibição da tabela no Streamlit
    # --------------------------------------------------------
    st.write("---")
    st.subheader("Tabela de Gastos: Cidade x Estrada")
    st.dataframe(
        df_ordenado.style.format({
            "Gasto Cidade (R$)": "{:.2f}",   # Formata com 2 casas decimais
            "Gasto Estrada (R$)": "{:.2f}",
            "Gasto Total (R$)": "{:.2f}"
        }),
        hide_index=True,
        use_container_width=True
    )

    # --------------------------------------------------------
    # Identificação dos carros mais econômicos
    # --------------------------------------------------------
    # Mais econômico na cidade
    melhor_cidade = df_ordenado.iloc[df_ordenado["Gasto Cidade (R$)"].idxmin()]["Modelo"]
    custo_cidade = df_ordenado.iloc[df_ordenado["Gasto Cidade (R$)"].idxmin()]["Gasto Cidade (R$)"]

    # Mais econômico na estrada
    melhor_estrada = df_ordenado.iloc[df_ordenado["Gasto Estrada (R$)"].idxmin()]["Modelo"]
    custo_estrada = df_ordenado.iloc[df_ordenado["Gasto Estrada (R$)"].idxmin()]["Gasto Estrada (R$)"]

    # Exibe mensagens destacadas para o usuário
    st.success(f"🚗 Mais econômico na cidade: **{melhor_cidade}**, gastando **R$ {custo_cidade:.2f}**")
    st.success(f"🛣️ Mais econômico na estrada: **{melhor_estrada}**, gastando **R$ {custo_estrada:.2f}**")
