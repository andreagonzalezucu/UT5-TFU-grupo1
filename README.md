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

## Identificación de Casos de Uso

Para el desarrollo del backend se tomó como base el modelo de clases realizado en la UT3 y el prototipo de interfaz desarrollado en la UT4. Se mantuvieron los casos de uso definidos previamente, realizando únicamente los ajustes necesarios para adaptarlos a la implementación de la API REST.

### Casos de uso implementados

#### Cajero

* Consultar menú de productos.
* Registrar un nuevo pedido.
* Consultar el detalle de un pedido.
* Registrar el pago de un pedido mediante la integración con un sistema de pagos externo.

#### Cocina

* Consultar pedidos confirmados.
* Cambiar el estado de un pedido a "En preparación".
* Cambiar el estado de un pedido a "Listo".

### Casos de uso adicionales incorporados

Durante el desarrollo se identificó la necesidad de implementar casos de uso complementarios que no estaban explícitamente definidos en etapas anteriores, solo estaban plasmados en los diagramas o bocetos hechos:

* Obtener un producto específico mediante su identificador.
* Consultar el listado completo de pedidos.
* Filtrar los pedidos visibles para cocina según su estado.
* Gestionar el flujo de estados del pedido.

Los estados definidos para un pedido son:

```text
PENDIENTE_PAGO → PAGADO → EN_PREPARACION → LISTO
```

## Desarrollo de la API REST

Se desarrolló una API REST utilizando Python y FastAPI, diseñada para cubrir los casos de uso identificados.

La arquitectura del proyecto se organiza en capas, separando las responsabilidades entre routers, servicios, modelos y esquemas de validación.

```text
Router → Service → Model
```

Esta organización permite mantener una baja dependencia entre componentes y facilita el mantenimiento y la escalabilidad del sistema.

### Principios SOLID aplicados

Durante el desarrollo se aplicaron los siguientes principios:

* **Single Responsibility Principle (SRP):** cada componente tiene una única responsabilidad.
* **Open/Closed Principle (OCP):** la estructura permite incorporar nuevas funcionalidades sin modificar el comportamiento existente.
* **Dependency Inversion Principle (DIP):** la lógica de negocio no depende directamente de sistemas externos, como el sistema de pagos.

### Patrones y buenas prácticas utilizadas

* Separación por capas.
* Uso de routers para organizar los endpoints.
* Uso de esquemas Pydantic para validación de datos.
* Integración desacoplada con un sistema de pagos externo mediante un servicio específico.

## Modificaciones y ajustes realizados

Durante el desarrollo no fue necesario realizar cambios significativos en el modelo de clases definido en la UT3.

Sin embargo, se incorporaron ajustes menores para reflejar adecuadamente el flujo de negocio identificado durante la implementación:

* Se definieron los estados del pedido.
* Se incorporó la entidad lógica de pago como integración con un sistema externo.
* Se separó la funcionalidad correspondiente a cocina en endpoints específicos.

El prototipo de interfaz de la UT4 se mantuvo sin modificaciones estructurales, ya que los cambios realizados no afectaron el flujo principal de interacción.

## Tests

Para facilitar la validación de los endpoints, se incluye una colección de Postman con ejemplos de uso.

La documentación interactiva generada automáticamente por FastAPI puede consultarse en:

```text
http://localhost:8001/docs
```

Una vez ejecutada la aplicación.

