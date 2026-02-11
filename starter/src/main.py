# Importamos FastAPI para crear la API
from fastapi import FastAPI

# Importamos Optional por si en el futuro necesitamos parámetros opcionales
from typing import Optional

# Creamos la instancia principal de la aplicación FastAPI
app = FastAPI(
    title="Mindfulness & Meditation API",  # Título que aparece en la documentación
    version="1.0.0",                      # Versión de la API
    description="API de Salud y Bienestar enfocada en meditación y mindfulness"
)

# --------------------------------------------------
# RF-01: Información general de la API
# Endpoint raíz que muestra datos básicos de la API
# --------------------------------------------------
@app.get("/")
async def api_info() -> dict:
    return {
        "name": "Mindfulness & Meditation API",  # Nombre de la API
        "version": "1.0.0",                      # Versión actual
        "domain": "salud-bienestar"              # Dominio del proyecto
    }

# --------------------------------------------------
# RF-02: Bienvenida personalizada al usuario
# Permite recibir el nombre por la URL y el idioma por query param
# --------------------------------------------------
@app.get("/user/{name}")
async def welcome_user(
    name: str,             # Nombre del usuario recibido por la ruta
    language: str = "es"   # Idioma opcional (por defecto español)
) -> dict:
    
    # Diccionario de mensajes según el idioma
    messages = {
        "es": f"Bienvenido a tu espacio de meditación, {name} 🧘",
        "en": f"Welcome to your meditation space, {name} 🧘",
        "fr": f"Bienvenue dans votre espace de méditation, {name} 🧘"
    }

    # Retorna el mensaje según el idioma
    # Si el idioma no existe, usa español por defecto
    return {"message": messages.get(language, messages["es"])}

# --------------------------------------------------
# RF-03: Información de una sesión de meditación
# Permite obtener información básica o completa
# --------------------------------------------------
@app.get("/session/{session_id}/info")
async def session_info(
    session_id: str,              # ID de la sesión
    detail_level: str = "basic"   # Nivel de detalle (basic o full)
) -> dict:

    # Información básica de la sesión
    basic = {
        "id": session_id,
        "type": "Meditation Session",
        "duration_minutes": 10
    }

    # Información completa de la sesión
    full = {
        **basic,  # Reutiliza la información básica
        "technique": "Respiración consciente",
        "difficulty": "Principiante",
        "benefits": [
            "Reducción del estrés",
            "Mejor enfoque"
        ]
    }

    # Retorna información completa solo si se solicita
    return full if detail_level == "full" else basic

# --------------------------------------------------
# RF-04: Servicio basado en la hora del día
# Devuelve el tipo de meditación recomendada
# --------------------------------------------------
@app.get("/service/schedule")
async def meditation_schedule(hour: int) -> dict:

    # Meditación de la mañana
    if 6 <= hour <= 11:
        return {
            "message": "Meditación matutina para empezar el día con calma",
            "available": ["Respiración", "Gratitud"]
        }

    # Meditación de la tarde
    elif 12 <= hour <= 17:
        return {
            "message": "Pausa consciente para reducir el estrés",
            "available": ["Mindfulness", "Escaneo corporal"]
        }

    # Meditación nocturna
    else:
        return {
            "message": "Meditación nocturna para un mejor descanso",
            "available": ["Relajación profunda", "Visualización"]
        }

# --------------------------------------------------
# RF-05: Health Check
# Verifica que la API esté funcionando correctamente
# --------------------------------------------------
@app.get("/health")
async def health_check() -> dict:
    return {
        "status": "healthy",          # Estado de la API
        "domain": "salud-bienestar"   # Dominio del servicio
    }

