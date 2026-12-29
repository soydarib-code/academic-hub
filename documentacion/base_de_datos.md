# Academic Hub

## Documentación de la base de datos

**Sistema gestor:** MySQL  
**Base de datos:** academic_hub  
**Modelo:** Relacional  
**Versión del documento:** 1.0  

---

## 1. Introducción

La base de datos de Academic Hub almacena la información
necesaria para gestionar una institución educativa.

Su estructura permite relacionar estudiantes,
profesores, materias, cursos, evaluaciones,
calificaciones, horarios y usuarios.

El modelo relacional utiliza claves primarias
y claves foráneas para identificar registros
y establecer relaciones entre las entidades.

## 2. Objetivos de la base de datos

- Centralizar la información académica.
- Reducir la duplicación de datos.
- Mantener la integridad referencial.
- Organizar la información por ciclos lectivos.
- Conservar registros históricos.
- Facilitar consultas académicas.
- Permitir operaciones administrativas.
- Gestionar cuentas y permisos.
- Generar indicadores estadísticos.

## 3. Organización de entidades

Las tablas se organizan en cinco grupos funcionales.

### Información institucional

- estudiantes
- profesores
- especialidades
- cursos
- materias

### Organización académica

- ciclos_lectivos
- periodos
- inscripciones
- asignaciones
- horarios

### Evaluación y seguimiento

- tipos_evaluacion
- evaluaciones
- calificaciones
- asistencias

### Trabajos prácticos

- tareas
- entregas

### Autenticación y seguridad

- roles
- usuarios
- intentos_login

## 4. Diccionario de datos

Las siguientes tablas describen los campos utilizados
durante el desarrollo del sistema.

Los tipos exactos, valores predeterminados y
restricciones deben verificarse con la definición
SQL almacenada en MySQL.

### 4.1. Tabla estudiantes

Almacena los datos personales de los estudiantes.

| Campo | Descripción |
|---|---|
| id_estudiante | Clave primaria del estudiante. |
| nombre | Nombre del estudiante. |
| apellido | Apellido del estudiante. |
| fecha_nacimiento | Fecha de nacimiento. |
| correo | Correo electrónico. |

Se relaciona con las tablas inscripciones y usuarios.

### 4.2. Tabla profesores

Almacena los datos personales de los profesores.

| Campo | Descripción |
|---|---|
| id_profesor | Clave primaria del profesor. |
| nombre | Nombre del profesor. |
| apellido | Apellido del profesor. |
| correo | Correo electrónico. |

Se relaciona con las tablas asignaciones y usuarios.

### 4.3. Tabla especialidades

Almacena las especialidades académicas
de la institución.

| Campo | Descripción |
|---|---|
| id_especialidad | Clave primaria. |
| nombre | Nombre de la especialidad. |
| descripcion | Descripción de la especialidad. |

Una especialidad puede estar asociada
a diferentes cursos.

### 4.4. Tabla cursos

Representa los cursos de la institución.

| Campo | Descripción |
|---|---|
| id_curso | Clave primaria del curso. |
| anio | Año académico o nivel del curso. |
| division | División del curso. |
| id_especialidad | Clave foránea de especialidades. |

Permite organizar los estudiantes según
su año, división y especialidad.

### 4.5. Tabla materias

Almacena las asignaturas de la institución.

| Campo | Descripción |
|---|---|
| id_materia | Clave primaria de la materia. |
| nombre | Nombre de la materia. |
| descripcion | Descripción de los contenidos generales. |

Ejemplos de materias:

- Matemática.
- Física.
- Lengua y Literatura.
- Programación.
- Redes.
- Sistemas Operativos.
- Electrónica.
- EFSI.

### 4.6. Tabla ciclos_lectivos

Almacena los ciclos académicos de la institución.

| Campo | Descripción |
|---|---|
| id_ciclo | Clave primaria. |
| anio | Año del ciclo lectivo. |
| fecha_inicio | Fecha de inicio. |
| fecha_fin | Fecha de finalización. |

Permite conservar información de diferentes
años académicos sin reemplazar registros anteriores.

### 4.7. Tabla periodos

Representa las divisiones temporales
de un ciclo lectivo.

| Campo | Descripción |
|---|---|
| id_periodo | Clave primaria. |
| id_ciclo | Clave foránea de ciclos_lectivos. |
| nombre | Nombre del período académico. |
| fecha_inicio | Fecha de inicio del período. |
| fecha_fin | Fecha de finalización del período. |

Los períodos pueden representar trimestres,
cuatrimestres u otras divisiones académicas.

### 4.8. Tabla inscripciones

Relaciona estudiantes con cursos y ciclos lectivos.

| Campo | Descripción |
|---|---|
| id_inscripcion | Clave primaria. |
| id_estudiante | Clave foránea de estudiantes. |
| id_curso | Clave foránea de cursos. |
| id_ciclo | Clave foránea de ciclos_lectivos. |
| fecha_inscripcion | Fecha de inscripción. |
| estado | Estado administrativo de la inscripción. |

Esta tabla permite conservar el historial
académico de cada estudiante.

El modelo contempla una inscripción por
estudiante y ciclo lectivo.

### 4.9. Tabla asignaciones

Relaciona profesores, materias, cursos
y ciclos lectivos.

| Campo | Descripción |
|---|---|
| id_asignacion | Clave primaria. |
| id_profesor | Clave foránea de profesores. |
| id_materia | Clave foránea de materias. |
| id_curso | Clave foránea de cursos. |
| id_ciclo | Clave foránea de ciclos_lectivos. |

Las asignaciones determinan qué profesor
está relacionado con una materia y curso.

También permiten limitar las operaciones
académicas según los permisos del profesor.

### 4.10. Tabla tipos_evaluacion

Almacena la clasificación de las evaluaciones.

| Campo | Descripción |
|---|---|
| id_tipo | Clave primaria. |
| nombre | Nombre del tipo de evaluación. |
| descripcion | Descripción del tipo de evaluación. |

Puede utilizarse para clasificar pruebas,
exámenes, trabajos prácticos y otras instancias.

### 4.11. Tabla evaluaciones

Almacena las evaluaciones creadas por los profesores.

| Campo | Descripción |
|---|---|
| id_evaluacion | Clave primaria. |
| id_asignacion | Clave foránea de asignaciones. |
| id_periodo | Clave foránea de periodos. |
| id_tipo | Clave foránea de tipos_evaluacion. |
| titulo | Título de la evaluación. |
| descripcion | Descripción de la evaluación. |
| fecha | Fecha de realización. |

Cada evaluación corresponde a una asignación
y a un período académico.

### 4.12. Tabla calificaciones

Almacena las notas obtenidas por los estudiantes.

| Campo | Descripción |
|---|---|
| id_calificacion | Clave primaria. |
| id_inscripcion | Clave foránea de inscripciones. |
| id_evaluacion | Clave foránea de evaluaciones. |
| nota | Calificación numérica. |
| observaciones | Observaciones de la calificación. |

El modelo contempla notas entre 1 y 10.

La combinación de inscripción y evaluación
identifica la calificación de un estudiante
en una instancia de evaluación.

### 4.13. Tabla asistencias

Almacena los registros diarios de asistencia.

| Campo | Descripción |
|---|---|
| id_asistencia | Clave primaria. |
| id_inscripcion | Clave foránea de inscripciones. |
| fecha | Fecha de la asistencia. |
| estado | Estado de asistencia. |
| observaciones | Observaciones adicionales. |

Estados contemplados:

- Presente.
- Ausente.
- Tarde.
- Justificado.

El modelo registra una asistencia por
inscripción y fecha.

### 4.14. Tabla horarios

Almacena los horarios académicos.

| Campo | Descripción |
|---|---|
| id_horario | Clave primaria. |
| id_asignacion | Clave foránea de asignaciones. |
| dia | Día de la semana. |
| hora_inicio | Hora de inicio. |
| hora_fin | Hora de finalización. |
| aula | Aula correspondiente. |

El backend comprueba superposiciones
de profesores, cursos y aulas.

### 4.15. Tabla tareas

Almacena los trabajos prácticos publicados.

| Campo | Descripción |
|---|---|
| id_tarea | Clave primaria. |
| id_asignacion | Clave foránea de asignaciones. |
| titulo | Título del trabajo. |
| descripcion | Consigna o descripción. |
| fecha_publicacion | Fecha de publicación. |
| fecha_entrega | Fecha límite de entrega. |

Cada tarea pertenece a una asignación académica.

### 4.16. Tabla entregas

Almacena las entregas realizadas por los estudiantes.

| Campo | Descripción |
|---|---|
| id_entrega | Clave primaria. |
| id_tarea | Clave foránea de tareas. |
| id_inscripcion | Clave foránea de inscripciones. |
| fecha_entrega | Fecha efectiva de entrega. |
| estado | Estado almacenado de la entrega. |
| enlace | Enlace HTTPS del trabajo realizado. |
| fecha_revision | Fecha de revisión del profesor. |

La fecha de entrega de esta tabla representa
el momento en que el estudiante realizó la entrega.

No debe confundirse con la fecha límite
almacenada en la tabla tareas.

La interfaz utiliza la existencia del enlace
y la fecha de revisión para determinar el
estado visual del trabajo.

### 4.17. Tabla roles

Almacena los tipos de usuario del sistema.

| Campo | Descripción |
|---|---|
| id_rol | Clave primaria. |
| nombre | Nombre del rol. |
| descripcion | Descripción de sus responsabilidades. |

Roles contemplados:

- Estudiante.
- Profesor.
- Administrador.

### 4.18. Tabla usuarios

Almacena las cuentas de acceso a Academic Hub.

| Campo | Descripción |
|---|---|
| id_usuario | Clave primaria. |
| id_rol | Clave foránea de roles. |
| id_estudiante | Referencia opcional a estudiantes. |
| id_profesor | Referencia opcional a profesores. |
| correo | Correo utilizado para iniciar sesión. |
| contrasena_hash | Hash de la contraseña. |
| activo | Estado de habilitación de la cuenta. |

Las contraseñas no deben almacenarse
en texto plano.

Cada cuenta utiliza un correo de acceso
que debe ser único.

Las referencias a estudiantes y profesores
dependen del rol asignado.

### 4.19. Tabla intentos_login

Almacena información utilizada para limitar
las solicitudes de autenticación.

| Campo | Tipo | Descripción |
|---|---|---|
| clave | CHAR(64) | Identificador generado mediante HMAC. |
| intentos | INT UNSIGNED | Cantidad de solicitudes. |
| expira_en | DATETIME | Vencimiento del intervalo. |

La clave funciona como identificador primario.

La fecha de expiración cuenta con un índice
para facilitar la eliminación de registros vencidos.

Esta tabla funciona de manera independiente
de las entidades académicas.

## 5. Diagrama entidad-relación

El siguiente DER representa las relaciones
conceptuales del sistema.

```mermaid
erDiagram
    ESPECIALIDADES ||--o{ CURSOS : clasifica

    ESTUDIANTES ||--o{ INSCRIPCIONES : realiza
    CURSOS ||--o{ INSCRIPCIONES : recibe
    CICLOS_LECTIVOS ||--o{ INSCRIPCIONES : organiza

    PROFESORES ||--o{ ASIGNACIONES : posee
    MATERIAS ||--o{ ASIGNACIONES : integra
    CURSOS ||--o{ ASIGNACIONES : recibe
    CICLOS_LECTIVOS ||--o{ ASIGNACIONES : organiza

    CICLOS_LECTIVOS ||--o{ PERIODOS : contiene

    ASIGNACIONES ||--o{ EVALUACIONES : genera
    PERIODOS ||--o{ EVALUACIONES : comprende
    TIPOS_EVALUACION ||--o{ EVALUACIONES : clasifica

    INSCRIPCIONES ||--o{ CALIFICACIONES : obtiene
    EVALUACIONES ||--o{ CALIFICACIONES : registra

    INSCRIPCIONES ||--o{ ASISTENCIAS : registra

    ASIGNACIONES ||--o{ HORARIOS : organiza

    ASIGNACIONES ||--o{ TAREAS : publica

    TAREAS ||--o{ ENTREGAS : recibe
    INSCRIPCIONES ||--o{ ENTREGAS : realiza

    ROLES ||--o{ USUARIOS : identifica

    ESTUDIANTES o|--o| USUARIOS : cuenta
    PROFESORES o|--o| USUARIOS : cuenta

    INTENTOS_LOGIN {
        string clave PK
        int intentos
        datetime expira_en
    }
```

La relación entre especialidades y cursos puede ser
opcional según las restricciones definidas en MySQL.

El diagrama debe contrastarse con el DER generado
directamente desde el esquema real.

## 6. Relaciones principales

| Entidad principal | Entidad relacionada | Relación conceptual |
|---|---|---|
| Especialidades | Cursos | Uno a muchos. |
| Estudiantes | Inscripciones | Uno a muchos. |
| Cursos | Inscripciones | Uno a muchos. |
| Ciclos lectivos | Inscripciones | Uno a muchos. |
| Profesores | Asignaciones | Uno a muchos. |
| Materias | Asignaciones | Uno a muchos. |
| Cursos | Asignaciones | Uno a muchos. |
| Ciclos lectivos | Asignaciones | Uno a muchos. |
| Ciclos lectivos | Períodos | Uno a muchos. |
| Asignaciones | Evaluaciones | Uno a muchos. |
| Períodos | Evaluaciones | Uno a muchos. |
| Tipos de evaluación | Evaluaciones | Uno a muchos. |
| Evaluaciones | Calificaciones | Uno a muchos. |
| Inscripciones | Calificaciones | Uno a muchos. |
| Inscripciones | Asistencias | Uno a muchos. |
| Asignaciones | Horarios | Uno a muchos. |
| Asignaciones | Tareas | Uno a muchos. |
| Tareas | Entregas | Uno a muchos. |
| Inscripciones | Entregas | Uno a muchos. |
| Roles | Usuarios | Uno a muchos. |
| Estudiantes | Usuarios | Uno a cero o uno. |
| Profesores | Usuarios | Uno a cero o uno. |

## 7. Claves primarias y foráneas

### Clave primaria

Identifica de manera única cada registro
dentro de una tabla.

Por ejemplo, `id_estudiante` identifica
a un estudiante.

### Clave foránea

Establece una referencia hacia un registro
existente en otra tabla.

Por ejemplo, `id_estudiante` dentro de
inscripciones relaciona una inscripción
con un estudiante.

Las claves foráneas contribuyen a mantener
la integridad referencial.

## 8. Normalización

El diseño separa la información en entidades
relacionadas para reducir redundancias.

Por ejemplo, el nombre de una materia
se almacena en la tabla materias.

Las asignaciones utilizan su identificador
en lugar de repetir el nombre y la descripción.

El modelo aplica principios de normalización:

- Separación de entidades.
- Uso de identificadores únicos.
- Eliminación de grupos repetidos.
- Reducción de dependencias innecesarias.
- Relación mediante claves foráneas.

La comprobación formal de las formas normales
requiere analizar las dependencias funcionales
y el esquema SQL definitivo.

## 9. Reglas de negocio

- Cada usuario debe tener un rol.
- Los correos de acceso deben ser únicos.
- Las cuentas desactivadas no pueden iniciar sesión.
- Los estudiantes se relacionan con cursos mediante inscripciones.
- Los profesores se relacionan con cursos mediante asignaciones.
- Las evaluaciones pertenecen a asignaciones.
- Las calificaciones deben estar entre 1 y 10.
- Las asistencias son registros diarios.
- Los horarios no deben superponerse.
- Las entregas deben pertenecer al curso del estudiante.
- Solo el profesor autorizado puede revisar una entrega.
- Las entregas revisadas no pueden ser modificadas por el estudiante.

Las restricciones pueden aplicarse en MySQL,
en Python o mediante una combinación de ambos.

## 10. Consultas SQL de referencia

### 10.1. Cantidad de estudiantes

```sql
SELECT COUNT(*) AS cantidad_estudiantes
FROM estudiantes;
```

### 10.2. Cantidad de profesores

```sql
SELECT COUNT(*) AS cantidad_profesores
FROM profesores;
```

### 10.3. Promedio general de calificaciones

```sql
SELECT ROUND(AVG(nota), 2) AS promedio_general
FROM calificaciones;
```

### 10.4. Promedio por materia

```sql
SELECT
    m.nombre AS materia,
    ROUND(AVG(ca.nota), 2) AS promedio
FROM calificaciones ca
INNER JOIN evaluaciones ev
    ON ca.id_evaluacion = ev.id_evaluacion
INNER JOIN asignaciones a
    ON ev.id_asignacion = a.id_asignacion
INNER JOIN materias m
    ON a.id_materia = m.id_materia
GROUP BY m.id_materia, m.nombre
ORDER BY promedio DESC;
```

### 10.5. Cantidad de inscripciones por ciclo

```sql
SELECT
    cl.anio,
    COUNT(i.id_inscripcion) AS cantidad
FROM ciclos_lectivos cl
LEFT JOIN inscripciones i
    ON cl.id_ciclo = i.id_ciclo
GROUP BY cl.anio
ORDER BY cl.anio;
```

### 10.6. Distribución de asistencias

```sql
SELECT
    estado,
    COUNT(*) AS cantidad
FROM asistencias
GROUP BY estado;
```

### 10.7. Trabajos revisados

```sql
SELECT COUNT(*) AS trabajos_revisados
FROM entregas
WHERE fecha_revision IS NOT NULL;
```

### 10.8. Calificaciones aprobadas

```sql
SELECT COUNT(*) AS aprobadas
FROM calificaciones
WHERE nota >= 6;
```

Estas consultas son ejemplos generales.

Las consultas utilizadas por los portales
incorporan filtros de usuario, rol y ciclo lectivo
para respetar los permisos correspondientes.

## 11. Verificación del esquema real

Para consultar las tablas existentes:

```sql
USE academic_hub;

SHOW TABLES;
```

Para consultar la estructura de una tabla:

```sql
DESCRIBE estudiantes;
```

Para consultar la definición completa:

```sql
SHOW CREATE TABLE entregas;
```

Para obtener el diccionario completo:

```sql
SELECT
    TABLE_NAME,
    COLUMN_NAME,
    COLUMN_TYPE,
    IS_NULLABLE,
    COLUMN_KEY,
    COLUMN_DEFAULT,
    EXTRA
FROM information_schema.COLUMNS
WHERE TABLE_SCHEMA = 'academic_hub'
ORDER BY TABLE_NAME, ORDINAL_POSITION;
```

Para consultar las claves foráneas:

```sql
SELECT
    TABLE_NAME,
    COLUMN_NAME,
    REFERENCED_TABLE_NAME,
    REFERENCED_COLUMN_NAME
FROM information_schema.KEY_COLUMN_USAGE
WHERE TABLE_SCHEMA = 'academic_hub'
AND REFERENCED_TABLE_NAME IS NOT NULL
ORDER BY TABLE_NAME, COLUMN_NAME;
```

Estas consultas permiten contrastar la
documentación con la estructura real de MySQL.

## 12. Seguridad de la base de datos

La comunicación con MySQL utiliza
credenciales almacenadas en variables de entorno.

Las contraseñas de usuarios de Academic Hub
se almacenan mediante hashes.

Los formularios y consultas deben validar
los datos antes de ejecutar operaciones.

Para producción se recomienda utilizar
un usuario MySQL con los permisos mínimos
necesarios para la aplicación.

## 13. Copias de seguridad

El respaldo realizado durante el desarrollo
se encuentra en:

```text
backups/academic_hub_backup.sql
```

El respaldo contempla la estructura y los datos
seleccionados durante la exportación.

Debe conservarse en un entorno privado.

La restauración debe comprobarse en una base
de datos de prueba antes de utilizarla
como mecanismo definitivo de recuperación.

## 14. Conclusión

La base de datos relacional constituye
el núcleo de almacenamiento de Academic Hub.

Su organización permite gestionar información
académica, relacionar entidades y generar
consultas para los tres portales.

El esquema SQL real es la referencia definitiva
para los tipos de datos, restricciones,
cardinalidades y valores permitidos.