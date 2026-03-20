# TCC-2026-S1-N17-G3

# 🦖 PaleontoData: Dashboard de Biodiversidade Fóssil

Este projeto faz parte do **Trabalho de Conclusão de Curso (TCC)** em Ciência de Dados da **UNIVESP** (Grupo 3 - 2026S1). [cite_start]O objetivo é integrar dados paleobiológicos e paleoclimáticos para visualização exploratória[cite: 174, 175].

## 📋 Sobre o Projeto
O dashboard permite correlacionar a ocorrência de fósseis com mudanças geológicas e climáticas globais. [cite_start]Utilizamos dados em tempo real da **Paleobiology Database (PBDB)** e reconstruções paleoclimáticas do projeto **PALEOMAP** (Christopher R. Scotese)[cite: 179, 180].

## 🛠️ Tecnologias Utilizadas
* **Linguagem:** Python 3.12+
* **Framework Web:** Streamlit
* **Visualização Geoespacial:** Folium / Streamlit-Folium
* **Manipulação de Dados:** Pandas / Requests
* **Infraestrutura:** Docker

## 🚀 Como Executar o Projeto

### Via Docker (Recomendado)
Certifique-se de ter o Docker instalado e execute:

```bash
# Build da imagem
make build

# Executar o container
make start