# Academic Hub

## Manual técnico

**Documento:** Documentación técnica del sistema  
**Versión del documento:** 1.0  
**Arquitectura:** Aplicación web cliente-servidor  

---

## 1. Introducción

Academic Hub es una aplicación web de gestión académica
desarrollada mediante Python, Flask y MySQL.

El sistema permite administrar información académica
a través de tres portales diferenciados mediante roles.

Su arquitectura separa la presentación visual,
la lógica de aplicación y la persistencia de datos.

## 2. Arquitectura general

El sistema utiliza una arquitectura de tres capas.

```mermaid
flowchart TD
    A[Usuario] --> B[Navegador web]
    B -->|Solicitud HTTP| C[Flask]
    C --> D[Autenticacion y permisos]
    D --> E[Logica de aplicacion]
    E --> F[MySQL Connector]
    F --> G[(Base de datos MySQL)]
    G --> F
    F --> E
    E --> H[Plantillas Jinja2]
    H -->|Respuesta HTML| B
```

### 2.1. Capa de presentación

Está compuesta por:

- HTML5.
- CSS3.
- JavaScript.
- SVG.
- Plantillas Jinja2.

Se encarga de presentar la información y permitir
la interacción del usuario con la aplicación.

### 2.2. Capa de aplicación

Está desarrollada mediante Python y Flask.

Sus responsabilidades incluyen:

- Recepción de solicitudes HTTP.
- Gestión de rutas.
- Autenticación.
- Control de acceso.
- Validación de formularios.
- Ejecución de operaciones académicas.
- Comunicación con MySQL.
- Generación de respuestas.

### 2.3. Capa de persistencia

Utiliza MySQL como sistema de gestión
de bases de datos relacionales.

La comunicación se realiza mediante
mysql-connector-python.

## 3. Entorno de desarrollo

| Herramienta | Función |
|---|---|
| Python | Lenguaje del backend. |
| Flask | Framework web. |
| Visual Studio Code | Editor de código. |
| MySQL Server | Servidor de base de datos. |
| MySQL Workbench | Administración de MySQL. |
| PowerShell | Ejecución de comandos. |
| Git | Control de versiones. |

El entorno utilizado durante el desarrollo
corresponde a Windows.

Las versiones de las dependencias se encuentran
registradas en `requirements.txt`.

## 4. Estructura del proyecto

```text
academic_hub/
├── .vscode/
├── backend/
├── backups/
├── database/
├── dataset/
├── documentacion/
├── frontend/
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

### 4.1. Backend

Los principales módulos del backend son:

| Archivo | Responsabilidad |
|---|---|
| app.py | Inicialización de Flask y rutas principales. |
| conexion.py | Conexión con MySQL. |
| autenticacion.py | Creación y autenticación de usuarios. |
| estudiantes.py | Consultas académicas de estudiantes. |
| profesores.py | Operaciones académicas de profesores. |
| administradores.py | Consultas administrativas. |
| crud_administrador.py | Creación y modificación de registros. |
| rutas_administrador.py | Rutas del módulo administrativo. |
| asistencias.py | Gestión de asistencia diaria. |
| rutas_asistencias.py | Rutas de asistencias. |
| horarios.py | Gestión y validación de horarios. |
| rutas_horarios.py | Rutas de horarios. |
| entregas.py | Registro y revisión de entregas. |
| rutas_entregas.py | Rutas de entregas. |
| estadisticas.py | Consultas y cálculos estadísticos. |
| rutas_estadisticas.py | Rutas de estadísticas. |
| perfiles.py | Consultas de perfiles y contraseñas. |
| rutas_perfiles.py | Rutas de perfiles. |
| seguridad.py | Protección de sesiones y solicitudes. |

Durante el desarrollo también se utilizaron
scripts auxiliares de integración, pruebas
y actualización de la identidad visual.

Entre ellos:

- integrar_horarios.py
- integrar_estadisticas.py
- integrar_perfiles.py
- integrar_seguridad.py
- actualizar_paleta.py

Estos scripts se utilizaron para incorporar
funcionalidades al proyecto existente.

No deben ejecutarse automáticamente cada vez
que se inicia la aplicación.

### 4.2. Frontend

```text
frontend/
├── static/
│   ├── css/
│   │   ├── estilos.css
│   │   ├── sistema-diseno.css
│   │   ├── acceso.css
│   │   ├── responsive.css
│   │   └── errores.css
│   ├── img/
│   │   └── logo.svg
│   └── js/
│       ├── main.js
│       ├── asistencias.js
│       ├── horarios.js
│       ├── entregas.js
│       ├── estadisticas.js
│       ├── perfil.js
│       └── interfaz.js
└── templates/
    ├── administrador/
    ├── estudiante/
    ├── profesor/
    ├── componentes/
    ├── estadisticas/
    ├── perfil/
    ├── errores/
    ├── index.html
    ├── login.html
    ├── estudiante.html
    ├── profesor.html
    ├── administrador.html
    ├── base_estudiante.html
    ├── base_profesor.html
    └── base_administrador.html
```

La estructura representa los componentes principales
utilizados durante el desarrollo.

### 4.3. Database

Contiene los scripts SQL relacionados con:

- Creación de la base de datos.
- Creación de tablas.
- Restricciones.
- Relaciones entre entidades.
- Configuración de seguridad.
- Consultas y carga de información, según los scripts disponibles.

### 4.4. Dataset

Contiene los conjuntos de datos ficticios
utilizados para poblar la base de datos.

### 4.5. Documentación

Contiene el manual de usuario, manual técnico,
modelo de datos, documentación visual y pruebas.

### 4.6. Respaldos

Las carpetas de respaldo conservan versiones
anteriores de archivos modificados durante
las etapas de integración.

La carpeta `backups/` contiene copias privadas
de la base de datos.

Estos elementos no son necesarios para ejecutar
la aplicación y no deben publicarse.

## 5. Dependencias

Las principales dependencias de Python son:

| Dependencia | Función |
|---|---|
| Flask | Framework web. |
| Werkzeug | Utilidades web y hashes de contraseñas. |
| mysql-connector-python | Comunicación con MySQL. |
| python-dotenv | Lectura de variables de entorno. |

Las versiones instaladas durante el desarrollo
se encuentran en `requirements.txt`.

Para instalar las dependencias:

```powershell
py -m pip install -r requirements.txt
```

## 6. Configuración del entorno

El archivo `.env` contiene los valores
utilizados para configurar la aplicación.

El archivo `.env.example` sirve como modelo.

| Variable | Descripción |
|---|---|
| DB_HOST | Dirección del servidor MySQL. |
| DB_PORT | Puerto del servidor MySQL. |
| DB_USER | Usuario de la base de datos. |
| DB_PASSWORD | Contraseña del usuario MySQL. |
| DB_NAME | Nombre de la base de datos. |
| SECRET_KEY | Clave secreta utilizada por Flask. |
| APP_ENV | Entorno de ejecución. |
| SESSION_MINUTES | Duración máxima de la sesión. |
| LOGIN_MAX_ATTEMPTS | Límite de solicitudes por cuenta. |
| LOGIN_IP_MAX_ATTEMPTS | Límite de solicitudes por dirección IP. |
| LOGIN_WINDOW_MINUTES | Duración del intervalo de intentos. |

Configuración local de referencia:

```dotenv
DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=root
DB_PASSWORD=
DB_NAME=academic_hub

SECRET_KEY=

APP_ENV=development
SESSION_MINUTES=120
LOGIN_MAX_ATTEMPTS=5
LOGIN_IP_MAX_ATTEMPTS=30
LOGIN_WINDOW_MINUTES=15
```

Los valores de contraseña y clave secreta
deben completarse de manera privada.

Para generar una clave secreta:

```powershell
py -c "import secrets; print(secrets.token_hex(32))"
```

En producción debe utilizarse un usuario MySQL
con permisos limitados, en lugar del usuario root.

## 7. Conexión con MySQL

El archivo `conexion.py` centraliza la comunicación
con la base de datos.

Las credenciales se recuperan mediante
variables de entorno.

Las operaciones siguen el siguiente flujo:

1. Establecer la conexión.
2. Crear el cursor.
3. Ejecutar la consulta.
4. Recuperar o modificar los registros.
5. Confirmar o revertir la transacción, si corresponde.
6. Cerrar el cursor.
7. Cerrar la conexión.

Las consultas que reciben valores proporcionados
por los usuarios deben utilizar parámetros.

Ejemplo:

```python
cursor.execute(
    "SELECT * FROM estudiantes WHERE id_estudiante = %s",
    (id_estudiante,)
)
```

No deben concatenarse datos externos directamente
dentro de consultas SQL.

## 8. Organización de rutas

Flask administra las solicitudes realizadas
desde el navegador.

### 8.1. Rutas generales

| Ruta | Método |
|---|---|
| / | GET |
| /login | GET, POST |
| /logout | POST |

### 8.2. Rutas del estudiante

| Ruta | Función |
|---|---|
| /estudiante | Página de inicio. |
| /estudiante/notas | Calificaciones. |
| /estudiante/promedios | Promedios. |
| /estudiante/horarios | Horarios. |
| /estudiante/asistencias | Asistencias. |
| /estudiante/trabajos | Trabajos prácticos. |
| /estudiante/evaluaciones | Evaluaciones. |
| /estudiante/entregas | Entregas. |
| /estudiante/estadisticas | Estadísticas. |
| /estudiante/perfil | Perfil y contraseña. |

### 8.3. Rutas del profesor

| Ruta | Función |
|---|---|
| /profesor | Página de inicio. |
| /profesor/cursos | Cursos asignados. |
| /profesor/alumnos | Estudiantes. |
| /profesor/horarios | Horarios. |
| /profesor/calificaciones | Calificaciones. |
| /profesor/cargar_nota | Registro de notas. |
| /profesor/modificar_nota/ID | Modificación de notas. |
| /profesor/asistencias | Registro de asistencias. |
| /profesor/trabajos | Publicación de trabajos. |
| /profesor/evaluaciones | Creación de evaluaciones. |
| /profesor/entregas | Revisión de entregas. |
| /profesor/estadisticas | Estadísticas. |
| /profesor/perfil | Perfil y contraseña. |

### 8.4. Rutas del administrador

| Ruta | Función |
|---|---|
| /administrador | Página de inicio. |
| /administrador/usuarios | Gestión de usuarios. |
| /administrador/registros/SECCION | Consulta de registros. |
| /administrador/registros/SECCION/nuevo | Creación de registros. |
| /administrador/registros/SECCION/ID/editar | Modificación autorizada. |
| /administrador/horarios | Gestión de horarios. |
| /administrador/estadisticas | Estadísticas institucionales. |
| /administrador/perfil | Perfil y contraseña. |

Las rutas anteriores representan los accesos
principales del sistema.

Los módulos también incluyen rutas adicionales
para procesar formularios y operaciones específicas.

## 9. Blueprints

Los Blueprints permiten organizar las rutas
en módulos independientes.

Academic Hub utiliza Blueprints para:

- Administración.
- Asistencias.
- Horarios.
- Entregas.
- Estadísticas.
- Perfiles.

Cada Blueprint se registra en `app.py`.

Esta organización facilita la incorporación
de nuevas funcionalidades sin concentrar toda
la lógica en un único archivo.

## 10. Autenticación y autorización

### 10.1. Autenticación

El usuario ingresa su correo y contraseña.

El sistema consulta la cuenta correspondiente
y verifica el hash de la contraseña mediante Werkzeug.

Si las credenciales son válidas y la cuenta
está activa, se establece una sesión.

```mermaid
flowchart TD
    A[Formulario de login] --> B[Validar solicitud]
    B --> C[Comprobar limite de intentos]
    C --> D[Consultar usuario]
    D --> E{Credenciales validas}
    E -->|No| F[Mostrar error]
    E -->|Si| G{Cuenta activa}
    G -->|No| F
    G -->|Si| H[Crear sesion]
    H --> I{Rol}
    I --> J[Estudiante]
    I --> K[Profesor]
    I --> L[Administrador]
```

### 10.2. Autorización

El decorador `requiere_rol` protege las rutas.

Antes de permitir el acceso, comprueba:

- Existencia de una sesión.
- Existencia de la cuenta.
- Estado activo del usuario.
- Correspondencia entre el rol y la ruta.

Las operaciones académicas también deben
comprobar que los registros correspondan
al estudiante o profesor autenticado.

Ocultar un enlace en HTML no constituye
una medida suficiente de autorización.

Los permisos se validan en el backend.

## 11. Gestión de sesiones

Las sesiones de Flask utilizan cookies firmadas.

La configuración contempla:

- SESSION_COOKIE_HTTPONLY.
- SESSION_COOKIE_SAMESITE.
- SESSION_COOKIE_SECURE en producción.
- Tiempo máximo de duración.
- Invalidación al desactivar una cuenta.
- Invalidación al cambiar la contraseña.

La sesión contiene los identificadores
necesarios para reconocer al usuario.

No debe contener contraseñas en texto plano.

Las cookies firmadas protegen la integridad
de su contenido, pero no lo cifran.

## 12. Protección CSRF

Los formularios POST utilizan un token
asociado a la sesión del usuario.

Flask comprueba el token recibido antes
de procesar la operación.

Si el token no existe o no coincide,
la solicitud se rechaza.

Ejemplo de campo HTML:

```html
<input type="hidden"
       name="csrf_token"
       value="{{ csrf_token() }}">
```

## 13. Control de intentos de inicio de sesión

La tabla `intentos_login` permite registrar
solicitudes de autenticación.

Configuración local:

- Cinco solicitudes por cuenta.
- Treinta solicitudes por dirección IP.
- Intervalos fijos de quince minutos.

Los identificadores se generan mediante HMAC.

Esto evita almacenar directamente el correo
y la dirección IP en esta tabla.

El límite contempla todas las solicitudes de login,
incluidas las exitosas.

Cuando se supera el límite, la aplicación
devuelve un error HTTP 429.

En producción deberá ajustarse la configuración
según la infraestructura y los proxies utilizados.

## 14. Gestión académica

### 14.1. Calificaciones

Las calificaciones se relacionan con
una inscripción y una evaluación.

Se valida:

- La pertenencia del estudiante al curso.
- La autorización del profesor.
- La existencia de la evaluación.
- El rango de la nota, entre 1 y 10.

### 14.2. Asistencias

Las asistencias se registran utilizando
la inscripción del estudiante y la fecha.

El modelo contempla una asistencia diaria
por inscripción.

No diferencia la asistencia por materia
ni por hora de clase.

### 14.3. Horarios

Los horarios se relacionan con asignaciones.

El módulo comprueba:

- Validez del día de la semana.
- Orden de las horas.
- Existencia de la asignación.
- Superposición de profesores.
- Superposición de cursos.
- Superposición de aulas.

### 14.4. Entregas

Las entregas se relacionan con una tarea
y una inscripción.

Se almacenan enlaces HTTPS y fechas.

Las entregas revisadas se bloquean
frente a nuevas modificaciones del estudiante.

El sistema no descarga ni almacena
directamente el contenido de los enlaces.

### 14.5. Estadísticas

Los indicadores se generan mediante
consultas SQL y operaciones de agregación.

Se utilizan funciones como:

- COUNT.
- SUM.
- AVG.
- ROUND.
- GROUP BY.

Python prepara los resultados para
su representación mediante JavaScript.

## 15. Gestión de errores

La aplicación contempla páginas personalizadas
para los códigos:

- 400.
- 403.
- 404.
- 413.
- 429.
- 500.

Los mensajes presentados al usuario
no deben exponer consultas SQL, contraseñas,
rutas internas ni información sensible.

Los detalles técnicos deben utilizarse
únicamente para el diagnóstico autorizado.

## 16. Cabeceras de seguridad

La implementación incorpora:

- X-Content-Type-Options.
- X-Frame-Options.
- Referrer-Policy.
- Permissions-Policy.
- Cache-Control para páginas dinámicas.
- Strict-Transport-Security en producción.

El uso de HSTS y cookies Secure requiere
una infraestructura HTTPS correctamente configurada.

## 17. Sistema de diseño

Los estilos visuales se organizan en:

| Archivo | Función |
|---|---|
| estilos.css | Estilos generales y módulos existentes. |
| sistema-diseno.css | Variables y componentes visuales. |
| acceso.css | Página principal y login. |
| responsive.css | Adaptaciones de pantalla. |
| errores.css | Páginas de error. |

Los portales utilizan una plantilla compartida
para mantener consistencia visual y funcional.

La iconografía se genera mediante SVG.

## 18. Ejecución local

Para iniciar la aplicación:

```powershell
py backend/app.py
```

Dirección local:

http://127.0.0.1:5000

El modo debug se encuentra desactivado
en la configuración de seguridad incorporada.

El servidor de desarrollo de Flask
no debe utilizarse como servidor público
definitivo de producción.

## 19. Copias de seguridad

La base de datos puede exportarse
mediante MySQL Workbench.

Procedimiento:

1. Acceder a Server.
2. Seleccionar Data Export.
3. Seleccionar academic_hub.
4. Marcar todas las tablas.
5. Seleccionar Dump Structure and Data.
6. Seleccionar Export to Self-Contained File.
7. Incluir la creación del esquema.
8. Ejecutar Start Export.

El respaldo local se guarda en:

```text
backups/academic_hub_backup.sql
```

El archivo puede contener información sensible.

No debe publicarse en GitHub.

Antes de restaurar un respaldo, se recomienda
verificar su contenido y realizar la importación
en un entorno de prueba separado.

## 20. Mantenimiento

Para comprobar la sintaxis de Python:

```powershell
py -m compileall backend
```

Para revisar las dependencias:

```powershell
py -m pip install pip-audit
```

```powershell
py -m pip_audit -r requirements.txt
```

Los resultados deben analizarse antes de realizar
actualizaciones que puedan afectar la compatibilidad.

## 21. Control de versiones

Git se utiliza para registrar los cambios
realizados durante el desarrollo.

Los archivos privados se excluyen mediante `.gitignore`.

Antes de publicar el repositorio se debe verificar
que no contenga:

- Credenciales.
- Claves secretas.
- Copias completas de MySQL.
- Contraseñas.
- Datos personales reales.

## 22. Preparación para producción

Antes de publicar Academic Hub se debe completar:

- Configuración de un servidor de aplicaciones WSGI.
- Configuración de HTTPS.
- Configuración de MySQL remoto.
- Creación de un usuario MySQL con permisos limitados.
- Configuración segura de variables de entorno.
- Revisión de dependencias.
- Validación de permisos y consultas SQL.
- Revisión de sesiones y control de intentos.
- Configuración de una política CSP compatible.
- Pruebas integrales.
- Estrategia de respaldos y recuperación.

## 23. Limitaciones técnicas actuales

- Las entregas se realizan mediante enlaces externos.
- No existe almacenamiento directo de archivos.
- La revisión de una entrega no genera una nota.
- La asistencia se registra diariamente, no por materia.
- No todas las entidades administrativas permiten eliminar registros.
- El tratamiento de inscripciones inactivas requiere revisión.
- No existe todavía un historial completo de modificaciones.
- El mecanismo de recuperación de contraseña no está implementado.
- La configuración definitiva de producción está pendiente.

## 24. Conclusión

Academic Hub integra una arquitectura modular
orientada a la gestión académica.

La separación entre frontend, backend
y base de datos permite mantener y ampliar
las funcionalidades de manera organizada.

La validación integral y la configuración
de infraestructura son necesarias antes
de su utilización en producción.