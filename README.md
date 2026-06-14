# UT5-TFU-grupo1

# Instalación y ejecución del proyecto

## 1. Crear entorno virtual

Windows:

```bash
python -m venv venv
```

---

## 2. Activar entorno virtual

PowerShell:

```bash
.\venv\Scripts\Activate.ps1
```

CMD:

```bash
venv\Scripts\activate.bat
```

Si la activación fue correcta, debería aparecer:

```text
(venv)
```

al comienzo de la línea de comandos.

---

## 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

---

## 4. Posicionarse en la carpeta backend

```bash
cd backend
```

---

## 5. Ejecutar la API

```bash
uvicorn app.main:app --reload --port 8001
```

La terminal debería mostrar algo similar a:

```text
INFO: Uvicorn running on http://127.0.0.1:8001
```

---

## 6. Acceder a la documentación Swagger

Abrir en el navegador:

```text
http://localhost:8001/docs
```

Desde allí es posible probar todos los endpoints disponibles.

---

## 7. Generar archivo de dependencias (solo para desarrolladores)

Si se instala una nueva librería, actualizar el archivo de dependencias ejecutando:

```bash
pip freeze > requirements.txt
```

Luego realizar commit de los cambios.

---

## Tecnologías utilizadas

* Python 3.x
* FastAPI
* Uvicorn
* Pydantic
* Git / GitHub

```
```
