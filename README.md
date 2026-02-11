#  Mindfulness & Meditation API

##  Descripción del Proyecto

Este proyecto consiste en el desarrollo de una **API REST básica** enfocada en el dominio de **Salud y Bienestar**, específicamente en **meditación y mindfulness**, utilizando **FastAPI** y **Docker**.

La API permite:

* Obtener información general del servicio
* Dar la bienvenida personalizada a usuarios
* Consultar información de sesiones de meditación
* Mostrar servicios disponibles según la hora del día
* Verificar el estado de salud de la API

El proyecto fue desarrollado como parte del **Bootcamp de FastAPI – Semana 01**, aplicando conceptos fundamentales como:

* Dockerización de aplicaciones
* Programación asíncrona
* Type hints en Python
* Uso de parámetros *path* y *query*
* Documentación automática con Swagger

---

##  Objetivos

* Configurar correctamente un proyecto FastAPI con Docker
* Aplicar type hints de forma correcta
* Crear endpoints claros y coherentes con el dominio
* Adaptar un dominio genérico a uno propio (Mindfulness)
* Documentar y probar la API mediante Swagger

---

##  Dominio del Proyecto

**Dominio:** Salud y Bienestar
**Tema:** Meditación y Mindfulness
**API:** Mindfulness & Meditation API

Este dominio fue elegido para ofrecer mensajes positivos, información clara y una estructura coherente con aplicaciones de bienestar mental.

---

##  Estructura del Proyecto

```
mindfulness-api/
├── README.md
└── starter/
    ├── Dockerfile
    ├── docker-compose.yml
    ├── pyproject.toml
    └── src/
        └── main.py
```

---

##  Tecnologías Utilizadas

* **Python 3.12**
* **FastAPI**
* **Uvicorn**
* **Docker & Docker Compose**
* **Swagger / OpenAPI**

---

##  Cómo Ejecutar el Proyecto

### 1️⃣ Requisitos Previos

* Docker instalado
* Docker Compose instalado

---

### 2️⃣ Clonar el repositorio

```bash
git clone <url-del-repositorio>
cd mindfulness-api/starter
```

---

### 3️⃣ Levantar el servidor

```bash
docker compose up --build
```

Cuando el servidor esté activo verás un mensaje como:

```
Uvicorn running on http://0.0.0.0:8000
```

---

### 4️⃣ Acceder a la documentación

*  Swagger UI: [http://localhost:8000/docs](http://localhost:8000/docs)
*  OpenAPI JSON: [http://localhost:8000/openapi.json](http://localhost:8000/openapi.json)

---

##  Endpoints Implementados

###  RF-01: Información de la API

**GET /**

Retorna información general del servicio.

**Respuesta:**

```json
{
  "name": "Mindfulness & Meditation API",
  "version": "1.0.0",
  "domain": "mindfulness"
}
```

---

###  RF-02: Bienvenida Personalizada

**GET /user/{name}**

Parámetros:

* `name` (path): nombre del usuario
* `language` (query, opcional): es | en | fr

Ejemplo:

```http
GET /user/Santiago?language=en
```

Respuesta:

```json
{
  "message": "Welcome to mindfulness, Santiago!"
}
```

---

###  RF-03: Información de Sesión

**GET /session/{session_id}/info**

Parámetros:

* `session_id` (path): identificador de la sesión
* `detail_level` (query): basic | full

Ejemplo:

```http
GET /session/1/info?detail_level=full
```

Respuesta:

```json
{
  "id": 1,
  "type": "Guided Meditation",
  "duration": 30,
  "level": "Beginner",
  "instructor": "Ana Zen"
}
```

---

###  RF-04: Servicio Según Horario

**GET /service/schedule**

Parámetros:

* `hour` (query): 0 a 23

Ejemplo:

```http
GET /service/schedule?hour=8
```

Respuesta:

```json
{
  "message": "Morning mindfulness session",
  "available": ["breathing", "focus"]
}
```

---

### 🔹 RF-05: Health Check

**GET /health**

Respuesta:

```json
{
  "status": "healthy",
  "domain": "mindfulness"
}
```

---

##  Buenas Prácticas Aplicadas

* Uso correcto de **type hints**
* Endpoints claros y coherentes
* Código limpio y legible
* Dominio adaptado (no genérico)
* Docker funcionando correctamente

---

##  Estado del Proyecto

✔ API funcional
✔ Docker operativo
✔ Documentación accesible
✔ Cumple todos los requisitos del enunciado

---

##  Conclusión

Este proyecto demuestra la correcta comprensión de los conceptos básicos de FastAPI y Docker, aplicados a un dominio realista y original enfocado en el bienestar mental.

La API está lista para ser extendida con autenticación, base de datos o nuevos servicios en futuras iteraciones.

---

 *Proyecto desarrollado por el aprendiz como parte del proceso de formación en FastAPI.*
