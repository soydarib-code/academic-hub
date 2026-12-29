# Academic Hub

## Manual de usuario

**Documento:** Manual funcional de la aplicación  
**Versión del documento:** 1.0  
**Sistema:** Academic Hub  

---

## 1. Introducción

Academic Hub es una plataforma web destinada a facilitar
la gestión y organización de la información académica
de una institución educativa.

El sistema permite que estudiantes, profesores y
administradores accedan a diferentes funcionalidades
desde una misma plataforma.

Cada usuario dispone de un portal específico,
determinado por los permisos de su cuenta.

## 2. Requisitos de utilización

Para utilizar Academic Hub se necesita:

- Una computadora, tablet o teléfono celular.
- Un navegador web.
- Una cuenta de usuario habilitada.
- Acceso al servidor donde se ejecuta la aplicación.

En el entorno de desarrollo local, la aplicación
está disponible en:

http://127.0.0.1:5000

Esta dirección corresponde al equipo donde se ejecuta
Flask. No representa una dirección pública de internet.

## 3. Página principal

La página principal presenta la identidad visual
y las características generales de Academic Hub.

Desde esta página es posible:

- Conocer las funcionalidades de la plataforma.
- Consultar la información de los tres portales.
- Acceder al inicio de sesión.

Para ingresar al sistema, seleccionar el botón
"Iniciar sesión" o "Acceder a la plataforma".

## 4. Inicio de sesión

Para iniciar sesión:

1. Ingresar el correo electrónico asociado a la cuenta.
2. Ingresar la contraseña correspondiente.
3. Presionar el botón "Iniciar sesión".

La plataforma identifica automáticamente el rol
del usuario y lo dirige a su portal correspondiente.

No es necesario seleccionar manualmente un tipo de usuario.

El formulario permite mostrar u ocultar la contraseña
mediante el botón correspondiente.

Si los datos son incorrectos, aparecerá un mensaje
informando que no fue posible iniciar sesión.

Las solicitudes de inicio de sesión están limitadas
como medida de seguridad.

## 5. Navegación general

Los portales cuentan con un menú lateral que permite
acceder a las diferentes secciones del sistema.

En computadoras, el menú permanece visible.

En celulares y tablets pequeñas, la navegación
se presenta mediante un menú hamburguesa.

La sección activa se destaca visualmente para
facilitar la orientación del usuario.

La opción "Mi cuenta" permite acceder al perfil.

---

## 6. Portal del estudiante

El portal del estudiante permite consultar su información
académica y realizar actividades relacionadas con su cursada.

### 6.1. Página de inicio

Presenta accesos rápidos a las funcionalidades
disponibles para el estudiante.

### 6.2. Calificaciones

Permite consultar las notas registradas por los profesores.

La información puede incluir:

- Materia.
- Evaluación.
- Calificación.
- Observaciones, cuando estén disponibles.

Las calificaciones son de solo lectura para el estudiante.

No es posible modificarlas desde este portal.

### 6.3. Promedios

Permite consultar los promedios obtenidos en las materias.

Los promedios se calculan utilizando las calificaciones
registradas en la base de datos.

### 6.4. Horarios

Permite visualizar los horarios correspondientes
a las asignaciones del curso.

Incluye información como:

- Materia.
- Día de la semana.
- Hora de inicio.
- Hora de finalización.
- Aula.

El usuario puede seleccionar el ciclo lectivo
cuando la interfaz ofrece este filtro.

### 6.5. Asistencias

Permite consultar el registro de asistencia académica.

Los estados contemplados son:

| Estado | Significado |
|---|---|
| Presente | El estudiante asistió. |
| Ausente | El estudiante no asistió. |
| Tarde | El estudiante ingresó después del horario. |
| Justificado | La ausencia cuenta con una justificación registrada. |

El estudiante no puede modificar sus asistencias.

### 6.6. Evaluaciones

Permite consultar las evaluaciones programadas
por los profesores.

La información incluye, según los registros disponibles:

- Materia.
- Título.
- Tipo de evaluación.
- Fecha.
- Descripción.

### 6.7. Trabajos prácticos

Permite visualizar las actividades publicadas
por los profesores del curso.

Cada trabajo puede presentar:

- Materia.
- Título.
- Descripción.
- Fecha de publicación.
- Fecha límite de entrega.

### 6.8. Mis entregas

Permite realizar y consultar las entregas de
trabajos prácticos.

Para entregar un trabajo:

1. Ingresar a "Mis entregas".
2. Seleccionar el ciclo lectivo correspondiente.
3. Buscar el trabajo práctico.
4. Completar el campo con un enlace HTTPS válido.
5. Presionar "Realizar entrega".
6. Confirmar la operación.

La entrega puede realizarse mediante un enlace
de una plataforma externa, como Google Drive
o GitHub.

El estudiante debe asegurarse de que el profesor
tenga permisos para acceder al enlace compartido.

Academic Hub no almacena directamente los archivos.

### 6.9. Estados de entrega

| Estado | Significado |
|---|---|
| Pendiente | El trabajo todavía no fue entregado. |
| Entregado | Se registró la entrega del trabajo. |
| Revisado | El profesor registró su revisión. |

Las entregas realizadas después de la fecha límite
se identifican como fuera de término.

El estudiante puede actualizar el enlace mientras
el trabajo no haya sido revisado.

Una vez revisado, la modificación queda bloqueada.

La revisión no equivale automáticamente a una calificación.

### 6.10. Estadísticas

Permite visualizar indicadores sobre el
rendimiento académico individual.

Entre ellos:

- Promedio general.
- Promedios por materia.
- Evolución mensual de calificaciones.
- Distribución de asistencias.
- Porcentaje de asistencia.
- Estado de trabajos prácticos.
- Cantidad de calificaciones aprobadas.

Los gráficos se generan utilizando los datos
registrados en el sistema.

Cuando no existen registros suficientes,
la plataforma informa que no hay datos disponibles.

### 6.11. Mi perfil

Permite consultar los datos personales y académicos
asociados a la cuenta.

Incluye:

- Nombre y apellido.
- Correo de acceso.
- Correo personal.
- Fecha de nacimiento.
- Rol.
- Inscripciones.
- Curso.
- Especialidad.
- Ciclo lectivo.

Los datos son de solo lectura.

Para solicitar modificaciones, el estudiante
debe comunicarse con la administración.

---

## 7. Portal del profesor

El portal del profesor permite gestionar las
actividades académicas de los cursos asignados.

### 7.1. Página de inicio

Presenta accesos a las funcionalidades de
organización y gestión académica.

### 7.2. Mis cursos

Permite consultar los cursos y materias asignados
al profesor durante el ciclo lectivo seleccionado.

### 7.3. Mis estudiantes

Permite visualizar los estudiantes inscriptos
en los cursos correspondientes.

Para consultar los estudiantes:

1. Seleccionar el ciclo lectivo.
2. Seleccionar el curso o asignación.
3. Consultar el listado de estudiantes.

### 7.4. Mis horarios

Permite consultar la distribución de clases
y horarios académicos asignados al profesor.

### 7.5. Crear evaluaciones

Para registrar una evaluación:

1. Ingresar a la sección "Evaluaciones".
2. Seleccionar la asignación académica.
3. Seleccionar el período académico.
4. Seleccionar el tipo de evaluación.
5. Ingresar el título.
6. Completar la descripción.
7. Seleccionar la fecha.
8. Confirmar la creación.

Las evaluaciones deben corresponder a las
asignaciones autorizadas del profesor.

### 7.6. Cargar calificaciones

Para cargar una calificación:

1. Ingresar a "Cargar calificaciones".
2. Seleccionar el ciclo lectivo.
3. Seleccionar el curso y materia.
4. Seleccionar el estudiante.
5. Seleccionar la evaluación.
6. Ingresar la calificación.
7. Completar las observaciones, si corresponde.
8. Guardar el registro.

Las calificaciones deben respetar la escala
establecida de 1 a 10.

El sistema realiza validaciones para evitar
registros incorrectos y operaciones no autorizadas.

### 7.7. Modificar calificaciones

Desde la sección "Calificaciones", el profesor
puede consultar las notas registradas.

Para modificar una nota:

1. Buscar el registro correspondiente.
2. Seleccionar la opción "Editar" o modificar.
3. Ingresar el nuevo valor.
4. Guardar los cambios.

Solo se pueden modificar las calificaciones
correspondientes a las asignaciones autorizadas.

### 7.8. Registrar asistencias

Para registrar las asistencias:

1. Ingresar a "Asistencias".
2. Seleccionar el ciclo lectivo.
3. Seleccionar la asignación.
4. Seleccionar la fecha.
5. Consultar los estudiantes.
6. Seleccionar el estado de cada estudiante.
7. Agregar observaciones cuando corresponda.
8. Guardar el registro.

El sistema permite marcar a todos los estudiantes
como presentes para agilizar el proceso.

Después pueden modificarse los estados individuales.

Las asistencias se registran por estudiante
y fecha, no por materia.

Por esta razón, profesores de un mismo curso
pueden consultar el registro diario compartido.

### 7.9. Publicar trabajos prácticos

Para publicar una actividad:

1. Ingresar a "Trabajos prácticos".
2. Seleccionar el curso y materia.
3. Ingresar el título.
4. Completar la descripción.
5. Seleccionar la fecha límite de entrega.
6. Presionar "Publicar trabajo".

El trabajo estará disponible para los estudiantes
correspondientes cuando se encuentre publicado.

### 7.10. Gestionar entregas

Permite consultar los trabajos realizados
por los estudiantes.

Para revisar una entrega:

1. Ingresar a "Gestionar entregas".
2. Seleccionar el ciclo lectivo.
3. Seleccionar el trabajo práctico.
4. Buscar al estudiante.
5. Presionar "Abrir trabajo".
6. Revisar el contenido del enlace.
7. Regresar a Academic Hub.
8. Seleccionar "Marcar revisado".
9. Confirmar la operación.

Después de la revisión, el estudiante no podrá
actualizar el enlace registrado.

La plataforma identifica las entregas tardías.

### 7.11. Estadísticas

Permite consultar indicadores de los cursos
y asignaciones correspondientes al profesor.

Incluye:

- Promedio general.
- Promedios por materia.
- Evolución de calificaciones.
- Distribución de asistencias.
- Estado de trabajos prácticos.
- Rendimiento por curso.
- Calificaciones aprobadas y desaprobadas.

### 7.12. Mi perfil

Permite consultar los datos personales,
correo de acceso y asignaciones académicas.

También permite modificar la contraseña de acceso.

---

## 8. Portal del administrador

El portal del administrador permite gestionar
la organización institucional del sistema.

### 8.1. Página de inicio

Presenta indicadores generales y accesos
a los registros institucionales.

### 8.2. Usuarios

Permite administrar las cuentas del sistema.

Para crear un usuario:

1. Ingresar a "Usuarios".
2. Completar el correo de acceso.
3. Ingresar una contraseña inicial.
4. Seleccionar el rol correspondiente.
5. Asociar un estudiante o profesor, si corresponde.
6. Guardar la cuenta.

Las cuentas pueden activarse o desactivarse.

La desactivación impide que el usuario continúe
accediendo al sistema.

El administrador no puede desactivar su propia
cuenta mediante esta funcionalidad.

### 8.3. Estudiantes

Permite consultar, registrar y modificar
información de los estudiantes.

Los datos pueden incluir:

- Nombre.
- Apellido.
- Fecha de nacimiento.
- Correo electrónico.

### 8.4. Profesores

Permite consultar, registrar y modificar
información de los profesores.

### 8.5. Materias

Permite administrar las materias de la institución.

Para registrar una materia:

1. Seleccionar "Materias".
2. Presionar el botón de nuevo registro.
3. Ingresar el nombre de la materia.
4. Completar su descripción.
5. Guardar los datos.

Las descripciones permiten identificar el
contenido general de cada asignatura.

### 8.6. Cursos

Permite consultar y crear cursos.

Cada curso se identifica mediante su año,
división y especialidad, cuando corresponda.

### 8.7. Inscripciones

Permite relacionar estudiantes con cursos
y ciclos lectivos.

Las relaciones académicas históricas se encuentran
protegidas frente a determinadas modificaciones.

### 8.8. Asignaciones

Permite asociar profesores, materias, cursos
y ciclos lectivos.

Estas asignaciones determinan qué actividades
académicas puede gestionar cada profesor.

### 8.9. Horarios

Permite crear, consultar, modificar y eliminar
registros de horarios.

Para crear un horario:

1. Seleccionar la asignación académica.
2. Seleccionar el día de la semana.
3. Ingresar la hora de inicio.
4. Ingresar la hora de finalización.
5. Indicar el aula.
6. Guardar el horario.

El sistema comprueba posibles superposiciones
de profesores, cursos y aulas.

### 8.10. Ciclos lectivos

Permite registrar los años académicos y sus
correspondientes fechas de inicio y finalización.

### 8.11. Períodos académicos

Permite organizar las divisiones temporales
de cada ciclo lectivo.

Por ejemplo, trimestres o cuatrimestres.

### 8.12. Estadísticas institucionales

Permite visualizar información general sobre
el rendimiento académico de la institución.

Incluye:

- Promedio general de calificaciones.
- Promedios por materia.
- Rendimiento por curso.
- Evolución de calificaciones.
- Distribución de asistencias.
- Estado de trabajos prácticos.
- Resultados de evaluaciones.
- Estudiantes por especialidad.
- Inscripciones por año.

### 8.13. Mi perfil

Permite consultar la información de la cuenta
administrativa y modificar su contraseña.

---

## 9. Cambio de contraseña

Esta funcionalidad está disponible para
los tres tipos de usuario.

Para modificar la contraseña:

1. Ingresar a "Mi perfil".
2. Buscar la sección "Seguridad de la cuenta".
3. Ingresar la contraseña actual.
4. Ingresar la nueva contraseña.
5. Confirmar la nueva contraseña.
6. Presionar "Actualizar contraseña".
7. Confirmar el cambio.

La nueva contraseña debe:

- Tener entre 12 y 128 caracteres.
- Coincidir con su confirmación.
- Ser diferente de la contraseña actual.
- No estar compuesta únicamente por espacios.

Después de realizar el cambio, será necesario
volver a iniciar sesión.

Las sesiones anteriores están diseñadas para
invalidarse en su siguiente solicitud al servidor.

## 10. Cerrar sesión

Para finalizar el uso de Academic Hub,
seleccionar "Cerrar sesión" desde el menú principal.

Se recomienda cerrar sesión especialmente cuando
se utiliza una computadora compartida.

## 11. Mensajes y errores

| Código | Significado |
|---|---|
| 400 | Solicitud incorrecta. |
| 403 | Acceso denegado. |
| 404 | Página no encontrada. |
| 413 | Solicitud demasiado grande. |
| 429 | Límite de intentos alcanzado. |
| 500 | Error interno del servidor. |

Si aparece un error, leer el mensaje y seguir
las indicaciones de la interfaz.

No compartir contraseñas ni información privada
al solicitar asistencia técnica.

## 12. Uso desde celulares

Academic Hub dispone de un diseño adaptable.

En pantallas pequeñas:

- El menú lateral se convierte en un menú hamburguesa.
- Las tarjetas se reorganizan.
- Los formularios se ajustan al ancho disponible.
- Las tablas compatibles se presentan como tarjetas.
- Los gráficos se adaptan al espacio de la pantalla.

## 13. Recomendaciones de uso

- Mantener las credenciales de acceso en privado.
- Utilizar contraseñas diferentes para cada servicio.
- Cerrar sesión al finalizar.
- Verificar los datos antes de guardar un registro.
- Compartir los trabajos únicamente con los permisos necesarios.
- Comunicar errores al responsable de la administración.

## 14. Alcance

Este manual describe las funcionalidades desarrolladas
para Academic Hub en su entorno local.

El comportamiento de determinadas operaciones depende
de los registros disponibles en la base de datos
y de los permisos de cada usuario.