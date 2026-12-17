# PrestaLab 

Repositorio creado para la evaluación numero 4 de la asignatura Back End en la institución Inacap. Desarrollado por el Estudiante *Miguel Burgos*
---

## *Contexto*

El laboratorio de una institución educativa presta notebooks, proyectores y cámaras. Actualmente, los
préstamos se registran en una planilla, lo que dificulta conocer qué equipos están disponibles, quién los tiene y
cuáles fueron devueltos.

## *Objetivo*

Desarrollar una API RESTful con Django y Django REST Framework que integre persistencia en base de datos,
operaciones CRUD, validaciones y autenticación JWT, utilizando herramientas de inteligencia artificial como
apoyo y comprobando las recomendaciones incorporadas.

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
| categoria | Int (FK) |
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

