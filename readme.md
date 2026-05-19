# Sistema de Ranking  de ETF's  para la inversion.

Sistema de ranking dinámico de ETFs que evalúa y recomienda los mejores 20 ETFs basado en métricas de liquidez, costo y tracking error.

## Características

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

## 4.Ejecutar aplicación

python run_dynamic.py


Estructura del Proyecto
text
.
├── data_collection/     # Scrapers y listas de ETFs
├── database/            # Modelos y manejador de BD
├── dashboard/           # Aplicación Dash
├── scripts/             # Scripts utilitarios
├── docker-compose.yml   # Configuración Docker
├── Dockerfile          # Imagen Docker
└── requirements.txt    # Dependencias Python
🔄 Actualizaciones Automáticas
El sistema se actualiza automáticamente:

Diariamente a las 2:00 AM

Días de semana a las 10:00 AM (post-market)

👨‍💻 Autor
Patricio Alvial

GitHub: @palvial-tech

LinkedIn: [Patricio Alvial](https://www.linkedin.com/in/pperezalvial/)

📄 Licencia
© 2026 Patricio Alvial - Todos los derechos reservados

🤝 Contribuciones
Las contribuciones son bienvenidas. Por favor:

Fork el proyecto

Crea tu rama de características (git checkout -b feature/AmazingFeature)

Commit tus cambios (git commit -m 'Add AmazingFeature')

Push a la rama (git push origin feature/AmazingFeature)




Abre un Pull Request
Imagenes: 

<img width="1875" height="887" alt="image" src="https://github.com/user-attachments/assets/00d8b02f-14ec-4958-b8e5-c91818424ec2" />

<img width="1849" height="875" alt="image" src="https://github.com/user-attachments/assets/9448afd2-6fb1-4be8-b64e-9c7484303770" />

<img width="1795" height="878" alt="image" src="https://github.com/user-attachments/assets/83410826-bb99-4bf6-b692-b1f1c5f00946" />



