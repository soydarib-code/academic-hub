<p align="center">
    <img src="frontend/static/img/logo.svg"
         alt="Academic Hub"
         width="120">
</p>

<h1 align="center">Academic Hub</h1>

<p align="center">
    Sistema de gestión académica
</p>

<p align="center">
    Aprendé. Organizá. Conectá.
</p>

---

## Descripción

Academic Hub es una aplicación web de gestión académica
diseñada para centralizar la información, facilitar la
organización institucional y mejorar el acceso a los
recursos educativos.

La plataforma cuenta con tres portales diferenciados:
estudiante, profesor y administrador.

Cada usuario dispone de funcionalidades específicas
según su rol, sus responsabilidades y sus permisos
dentro del sistema.

El proyecto integra desarrollo frontend, backend,
bases de datos relacionales, seguridad informática
y diseño de experiencia e interfaz de usuario.

## Objetivo general

Desarrollar una plataforma web que permita gestionar
la información académica de una institución educativa
mediante un sistema centralizado, organizado,
interactivo y adaptable a diferentes dispositivos.

## Objetivos específicos

- Centralizar la información académica e institucional.
- Facilitar la administración de estudiantes y profesores.
- Gestionar cursos, materias y asignaciones académicas.
- Organizar horarios y ciclos lectivos.
- Registrar asistencias.
- Gestionar evaluaciones y calificaciones.
- Administrar trabajos prácticos y entregas.
- Visualizar estadísticas de rendimiento académico.
- Implementar autenticación y permisos por roles.
- Proteger las credenciales y los datos académicos.
- Desarrollar una interfaz responsive y accesible.

## Funcionalidades

### Portal del estudiante

- Consulta de calificaciones.
- Consulta de promedios por materia.
- Visualización de horarios.
- Consulta del registro de asistencias.
- Consulta de evaluaciones.
- Visualización de trabajos prácticos.
- Entrega de trabajos mediante enlaces HTTPS.
- Actualización de entregas antes de su revisión.
- Seguimiento del estado de las entregas.
- Visualización de estadísticas académicas.
- Consulta de información personal y académica.
- Cambio de contraseña.

### Portal del profesor

- Consulta de cursos y materias asignadas.
- Consulta de estudiantes.
- Visualización de horarios.
- Registro y modificación de calificaciones.
- Registro y modificación de asistencias.
- Creación de evaluaciones.
- Publicación de trabajos prácticos.
- Consulta de trabajos entregados.
- Revisión de entregas.
- Identificación de entregas fuera de término.
- Estadísticas de rendimiento académico.
- Consulta de asignaciones académicas.
- Configuración de perfil.
- Cambio de contraseña.

### Portal del administrador

- Gestión de usuarios.
- Creación de cuentas.
- Activación y desactivación de usuarios.
- Gestión de estudiantes.
- Gestión de profesores.
- Gestión de materias.
- Gestión de cursos.
- Gestión de inscripciones.
- Gestión de asignaciones académicas.
- Gestión de horarios.
- Gestión de ciclos lectivos.
- Gestión de períodos académicos.
- Estadísticas institucionales.
- Consulta de perfil.
- Cambio de contraseña.

## Tecnologías utilizadas

| Tecnología | Aplicación |
|---|---|
| Python | Desarrollo del backend. |
| Flask | Framework web y gestión de rutas. |
| MySQL | Sistema de gestión de bases de datos relacionales. |
| SQL | Creación, consulta y modificación de registros. |
| HTML5 | Estructura de las interfaces. |
| CSS3 | Diseño visual, animaciones y responsive. |
| JavaScript | Interactividad y gráficos dinámicos. |
| Jinja2 | Generación de plantillas HTML dinámicas. |
| SVG | Logo, iconografía y gráficos vectoriales. |
| Werkzeug | Generación y validación de hashes de contraseñas. |
| Python-dotenv | Administración de variables de entorno. |
| MySQL Connector | Comunicación entre Python y MySQL. |
| Git | Control de versiones. |
| Visual Studio Code | Entorno de desarrollo. |
| MySQL Workbench | Administración de la base de datos. |

## Arquitectura del sistema

Academic Hub utiliza una arquitectura organizada
en tres capas principales.

### Capa de presentación

Responsable de las interfaces con las que interactúan
los estudiantes, profesores y administradores.

Está desarrollada mediante HTML, CSS, JavaScript
y plantillas dinámicas de Jinja2.

### Capa de lógica de aplicación

Responsable de procesar solicitudes, validar datos,
gestionar permisos y ejecutar las operaciones académicas.

Está desarrollada mediante Python y Flask.

### Capa de persistencia

Responsable del almacenamiento y recuperación de
información mediante una base de datos relacional MySQL.

## Estructura del proyecto

La siguiente estructura representa el entorno
de desarrollo local.

```text
academic_hub/
├── .vscode/
├── backend/
├── backups/
├── database/
├── dataset/
├── documentacion/
│   ├── manual_usuario.md
│   ├── manual_tecnico.md
│   ├── base_de_datos.md
│   ├── diseno_ux_ui.md
│   └── pruebas.md
├── frontend/
│   ├── static/
│   │   ├── css/
│   │   ├── img/
│   │   └── js/
│   └── templates/
├── respaldos_diseno/
├── respaldos_estadisticas/
├── respaldos_perfiles/
├── respaldos_seguridad/
├── .env
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

### Descripción de carpetas y archivos

| Carpeta o archivo | Descripción |
|---|---|
| `.vscode/` | Configuraciones del entorno de desarrollo. |
| `backend/` | Lógica de aplicación, rutas, consultas y seguridad. |
| `backups/` | Copias de seguridad privadas de MySQL. |
| `database/` | Scripts SQL de creación y configuración. |
| `dataset/` | Conjuntos de datos ficticios del proyecto. |
| `documentacion/` | Documentación técnica, funcional y visual. |
| `frontend/` | Interfaces, estilos, imágenes y JavaScript. |
| `respaldos_diseno/` | Respaldos anteriores al rediseño visual. |
| `respaldos_estadisticas/` | Respaldos de la integración de estadísticas. |
| `respaldos_perfiles/` | Respaldos de la integración de perfiles. |
| `respaldos_seguridad/` | Respaldos de la integración de seguridad. |
| `.env` | Variables de entorno y credenciales privadas. |
| `.env.example` | Modelo de configuración del entorno. |
| `.gitignore` | Exclusiones del control de versiones. |
| `README.md` | Presentación general del proyecto. |
| `requirements.txt` | Dependencias necesarias de Python. |

## Base de datos

El sistema utiliza una base de datos relacional
denominada `academic_hub`.

El modelo contempla las siguientes 19 tablas:

| Tabla | Finalidad |
|---|---|
| estudiantes | Información de los estudiantes. |
| profesores | Información de los profesores. |
| especialidades | Especialidades académicas. |
| cursos | Cursos, años y divisiones. |
| materias | Materias y descripciones. |
| ciclos_lectivos | Ciclos lectivos de la institución. |
| periodos | Períodos académicos. |
| inscripciones | Inscripciones de estudiantes. |
| asignaciones | Asignaciones de profesores y materias. |
| tipos_evaluacion | Clasificación de evaluaciones. |
| evaluaciones | Evaluaciones académicas. |
| calificaciones | Notas de los estudiantes. |
| asistencias | Registro de asistencia diaria. |
| horarios | Organización de horarios. |
| tareas | Trabajos prácticos publicados. |
| entregas | Entregas y revisiones de trabajos. |
| roles | Clasificación de usuarios. |
| usuarios | Cuentas de acceso al sistema. |
| intentos_login | Control de intentos de autenticación. |

## Identidad visual

La identidad visual combina una estética educativa,
ilustraciones escolares y componentes modernos.

### Paleta cromática

| Color | HEX | Aplicación |
|---|---|---|
| Burgundy | #6C0820 | Navegación y títulos. |
| Cherry Blossom Pink | #F2AEBC | Hover y elementos destacados. |
| Misty Rose | #F2DCDB | Fondos generales. |
| Silver Lake Blue | #5A86CB | Gráficos y elementos secundarios. |
| Lapis Lazuli | #3D5D91 | Botones, enlaces y tablas. |

### Características

- Logo educativo personalizado.
- Iconografía SVG de contornos gruesos.
- Navegación lateral agrupada.
- Indicadores de navegación activa.
- Menú hamburguesa para celulares.
- Tarjetas informativas.
- Tablas adaptables.
- Formularios interactivos.
- Animaciones y microinteracciones.
- Gráficos estadísticos.
- Páginas personalizadas de error.
- Diseño responsive.

## Seguridad

El sistema incorpora medidas de protección como:

- Autenticación mediante correo y contraseña.
- Almacenamiento de contraseñas mediante hashes.
- Control de acceso basado en roles.
- Protección CSRF.
- Consultas SQL parametrizadas.
- Validación de datos del lado del servidor.
- Variables de entorno privadas.
- Limitación de solicitudes de inicio de sesión.
- Expiración de sesiones.
- Invalidación de sesiones al cambiar la contraseña.
- Cookies de sesión HttpOnly y SameSite.
- Configuración de cookies Secure para producción.
- Cabeceras de seguridad HTTP.
- Páginas personalizadas de error.
- Copias de seguridad de la base de datos.
- Exclusión de credenciales y respaldos mediante Git.

Estas medidas forman parte de la implementación del
proyecto y deben verificarse antes de un despliegue
en producción.

## Instalación local

### Requisitos

- Python 3.
- MySQL Server.
- MySQL Workbench, opcional para administrar MySQL.
- Git, para clonar el repositorio.
- Navegador web.

### 1. Instalar las dependencias

Desde la carpeta principal del proyecto:

```powershell
py -m pip install -r requirements.txt
```

### 2. Configurar las variables de entorno

Crear un archivo `.env` tomando como referencia
el archivo `.env.example`.

Completar los datos de conexión a MySQL.

Generar una clave secreta propia:

```powershell
py -c "import secrets; print(secrets.token_hex(32))"
```

Guardar el resultado en la variable `SECRET_KEY`
del archivo privado `.env`.

### 3. Configurar la base de datos

Crear la base de datos `academic_hub`.

Ejecutar los scripts SQL de creación de tablas,
carga de datos ficticios y configuración de seguridad.

La estructura y los datos deben cargarse respetando
el orden de las relaciones entre las tablas.

Las cuentas de acceso deben configurarse utilizando
el sistema de creación de usuarios y contraseñas
cifradas mediante hashes.

### 4. Iniciar la aplicación

```powershell
py backend/app.py
```

### 5. Acceder a Academic Hub

Abrir la siguiente dirección desde el navegador:

http://127.0.0.1:5000

## Documentación

- [Manual de usuario](documentacion/manual_usuario.md)
- [Manual técnico](documentacion/manual_tecnico.md)
- [Base de datos](documentacion/base_de_datos.md)
- [Diseño UX/UI](documentacion/diseno_ux_ui.md)
- [Pruebas del sistema](documentacion/pruebas.md)

## Privacidad

Academic Hub utiliza datos ficticios con fines educativos.

Los siguientes archivos y carpetas son privados
y no deben incorporarse al repositorio público:

- `.env`
- `backups/`
- `respaldos_diseno/`
- `respaldos_estadisticas/`
- `respaldos_perfiles/`
- `respaldos_seguridad/`

Estos elementos están contemplados dentro de `.gitignore`.

Las contraseñas reales, claves secretas, datos personales
y copias completas de la base de datos no deben publicarse.

## Estado del proyecto

Academic Hub se encuentra desarrollado para su
funcionamiento en un entorno local.

Los módulos principales están implementados.
Se contempla una etapa de validación integral,
documentación y preparación para el despliegue.

## Finalidad

Proyecto educativo que integra desarrollo de software,
programación, bases de datos, gestión académica,
seguridad informática y diseño UX/UI.