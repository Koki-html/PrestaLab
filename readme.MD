# PrestaLab 

Repositorio creado para la evaluación numero 4 de la asignatura Back End en la institución Inacap. Desarrollado por el Estudiante *Miguel Burgos*
---

## Integrantes

- Miguel Burgos
- [Agregar el nombre del segundo integrante]

---

## Instalación y ejecución

Desde la raíz del repositorio:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
cd PrestaLab
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

El proyecto utiliza SQLite. La API queda disponible en `http://127.0.0.1:8000/`.

Los usuarios comunes se pueden crear desde el administrador de Django (`/admin/`) sin marcar `is_staff`. El administrador debe marcar `is_staff=True` o crear el usuario mediante `createsuperuser`.

## Rutas de la API

Todas las rutas protegidas requieren el encabezado:

```http
Authorization: Bearer <access_token>
```

### Autenticación JWT

| Método | Ruta | Acceso | Descripción |
|---|---|---|---|
| POST | `/api/token/` | Público | Obtener `access` y `refresh` |
| POST | `/api/token/refresh/` | Público | Renovar el token de acceso |

Ejemplo de cuerpo para obtener tokens:

```json
{
  "username": "usuario",
  "password": "contraseña"
}
```

### Categorías

| Método | Ruta | Acceso | Cuerpo esperado |
|---|---|---|---|
| GET | `/api/categorias/listar/` | Usuario autenticado | Sin cuerpo |
| GET | `/api/categorias/detalle/<id>/` | Usuario autenticado | Sin cuerpo |
| POST | `/api/categorias/registrar/` | Administrador | `nombre`, `descripcion` |
| PUT | `/api/categorias/actualizar/<id>/` | Administrador | Campos parciales de la categoría |
| DELETE | `/api/categorias/eliminar/<id>/` | Administrador | Sin cuerpo |

Ejemplo:

```json
{
  "nombre": "Notebooks",
  "descripcion": "Equipos portátiles del laboratorio"
}
```

### Equipos

| Método | Ruta | Acceso | Cuerpo esperado |
|---|---|---|---|
| GET | `/api/equipos/listar/` | Usuario autenticado | Sin cuerpo |
| GET | `/api/equipos/detalle/<id>/` | Usuario autenticado | Sin cuerpo |
| POST | `/api/equipos/registrar/` | Administrador | `codigo`, `nombre`, `categoria`, `descripcion`, `activo` |
| PUT | `/api/equipos/actualizar/<id>/` | Administrador | Campos parciales del equipo |
| DELETE | `/api/equipos/eliminar/<id>/` | Administrador | Sin cuerpo |

Ejemplo:

```json
{
  "codigo": "NB-001",
  "nombre": "Notebook Lenovo",
  "categoria": 1,
  "descripcion": "Notebook para laboratorio",
  "activo": true
}
```

### Préstamos

| Método | Ruta | Acceso | Cuerpo esperado |
|---|---|---|---|
| GET | `/api/prestamos/` | Usuario autenticado | Sin cuerpo |
| GET | `/api/prestamos/<id>/` | Propietario o administrador | Sin cuerpo |
| POST | `/api/prestamos/registrar/` | Usuario autenticado; solo el administrador puede elegir otro usuario | `id_equipo`, `id_usuario` |
| PUT | `/api/prestamos/devolver/<id>/` | Propietario o administrador | Sin cuerpo |

Ejemplo:

```json
{
  "id_equipo": 1,
  "id_usuario": 2
}
```

El usuario común debe enviar su propio `id_usuario`; si intenta asignar el préstamo a otra persona, la API responde `403`. El administrador puede indicar el ID de cualquier usuario. La pauta de evaluación solicita obtener el usuario desde el token, por lo que recibir este campo en el cuerpo es una diferencia respecto de esa instrucción.

## *Contexto*

El laboratorio de una institución educativa presta notebooks, proyectores y cámaras. Actualmente, los
préstamos se registran en una planilla, lo que dificulta conocer qué equipos están disponibles, quién los tiene y
cuáles fueron devueltos.

## *Objetivo*

Desarrollar una API RESTful con Django y Django REST Framework que integre persistencia en base de datos,
operaciones CRUD, validaciones y autenticación JWT, utilizando herramientas de inteligencia artificial como
apoyo y comprobando las recomendaciones incorporadas.

## *Tecnologias usadas*

| Tecnologia | Versión | 
| --- | --- |
| Django | 6.1.4 |
| Django REST Framework | 3.18.3 |
| djangorestframework-simplejwt | 5.5.1 |
| SQLite | Incluido con Python |

## *Modelo de Base de Datos*

### Categoria

| Nombre | Valor |
| --- | --- |
| id | Int (PK) |
| nombre | Varchar |
| descripción | Varchar |

### Equipo

| Nombre | Valor | 
| --- | --- |
| id | Int (PK) |
| codigo | Varchar |
| nombre | Varchar |
| id_categoria | Int (FK) |
| descripción | Varchar |
| estado | Varchar |

### Prestamo

| Nombre | Valor |
| --- | --- |
| id | Int (PK) |
| id_equipo | Int (FK) |
| id_usuario | Int (FK) |
| Fecha Prestamo | Date | 
| Fecha Devolución | Date |

## *Funcionalidades Requeridas*

### Categorias
* Listar y Consultar categorías
* Crear, modificar y eliminar categorías.
* Impedir la eliminación de una categoría que tenga equipos asociados.

### Equipos
* Listar y consultar equipos.
* Crear, modificar y eliminar equipos.
* Informar si cada equipo está disponible para préstamo.
* Impedir la eliminiación de un equipo que tenga préstamos registrados. En ese caso, podrá marcarse como inactivo para conservar el historial.

### Préstamos
* Registrar el préstamo de un equipo disponible.
* Listar y consultar préstamos, respetando los permisos del usuario.
* Registrar la devolución de un préstamo.
* Conservar el historial: los préstamos no podrán eliminarse mediante la API.


## *Reglas de Negocio*

1. Un equipo inactivo no puede prestarse.
2. Un equipo no puede tener más de un préstamo vigente.
3. El usuario solicitante debe obtenerse del usuario autenticado. No debe aceptarse desde el cuerpo de la
solicitud.
4. La fecha de préstamo debe registrarse automáticamente.
5. La devolución debe registrar automáticamente su fecha.
6. Un préstamo ya devuelto no puede devolverse nuevamente.
7. No se permite cambiar el equipo ni el solicitante de un préstamo registrado.
8. Una solicitud rechazada no debe guardar cambios inválidos

## *Autenticación y Permisos* 

| Operación | Usuario Autenticado | Administrador (is_staff=True) |
|---|---|---|
| Consultar categorías y equipos | Permitido | Permitido |
| Crear, modificar o eliminar categorías y equipos | No permitido | Permitido |
| Registrar un préstamo para sí mismo | Permitido | Permitido |
| Consultar préstamos | Solo los propios | Todos |
| Registrar una devolución | Solo de sus propios préstamos | De cualquier préstamo |

## *Requerimientos técnicos*

* Utilizar Django, Django REST Framework y SQLite.
* Implementar las relaciones mediante el ORM.
* Incorporar serializers para procesar y representar datos.
* Intercambiar información en formato JSON.
* Utilizar métodos HTTP y códigos de respuesta coherentes con cada operación.
* Entregar mensajes comprensibles ante datos inválidos, registros inexistentes o acceso restringido.
* Incluir las migraciones y dependencias necesarias para ejecutar el proyecto.
* Mantener el código organizado, con nombres comprensibles e indentación correcta.

## *Uso de Inteligencia Artificial*

Fue usada Inteligencia Artificial generativa en el proceso de esta evaluación. Basandose su principal uso en depuración de codigo, como apoyo para la solución de errores de un modo más ágil. Permitiendo leer más rápido pantallas de Error, o identificar el problema. Cada solicitud fue revisada por el autor del Codigo y probada para que tuviera sentido con lo que se solicitaba.