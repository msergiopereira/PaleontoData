# Usa uma imagem leve do Python
FROM python:3.12-slim

# Define o diretório de trabalho
WORKDIR /app

RUN apt update && apt upgrade

# Copia os arquivos necessários
COPY src/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia o código do dashboard
COPY ./src/ .

# Expõe a porta padrão do Streamlit
EXPOSE 8501

HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health

# Comando para rodar a aplicação
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]