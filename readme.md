# ETF Dynamic Ranking System

Sistema de ranking dinámico de ETFs que evalúa y recomienda los mejores 20 ETFs basado en métricas de liquidez, costo y tracking error.

## 🚀 Características

- 📊 Análisis de más de 150 ETFs de todas las categorías
- 🏆 Ranking dinámico que se actualiza automáticamente
- 📈 Dashboard interactivo con visualizaciones
- 💾 Base de datos PostgreSQL para histórico
- 🐳 Dockerizado para fácil despliegue
- 🔄 Actualizaciones automáticas programadas

## 📋 Requisitos

- Docker y Docker Compose
- Git
- Python 3.9+ (para desarrollo local)

## 🛠️ Instalación y Ejecución

### Con Docker (Recomendado)

1. **Clonar el repositorio**
```bash
git clone https://github.com/TU_USUARIO/etf-dashboard.git
cd etf-dashboard

2.**Configurar variables de entorno**
cp .env.example .env
# Editar .env con tus configuraciones si es necesario



3.**Ejecutar con Docker Compose


docker-compose up -d

4. Acceder al dashboard
http://localhost:8050


**Desarrollo Local:


1.Crear entorno virtual

python -m venv etf_env
source etf_env/bin/activate  # Linux/Mac
# o
etf_env\Scripts\activate  # Windows

2.Instalar dependencias

pip install -r requirements.txt

3.Configurar PostgreSQL local

# Crear base de datos
createdb etf_analysis

4.Ejecutar aplicación

python run_dynamic.py