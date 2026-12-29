# Academic Hub

## Plan de pruebas y validación

**Documento:** Casos de prueba del sistema  
**Versión del documento:** 1.0  
**Entorno:** Desarrollo local  

---

## 1. Introducción

Este documento establece los casos de prueba
necesarios para verificar el funcionamiento
de Academic Hub.

Las pruebas contemplan funcionalidades académicas,
autenticación, seguridad, interfaz y base de datos.

## 2. Objetivos

- Verificar el funcionamiento de los módulos.
- Comprobar la integridad de la información.
- Validar los permisos de los usuarios.
- Detectar errores de ejecución.
- Comprobar el diseño responsive.
- Evaluar los formularios.
- Identificar posibles problemas de seguridad.
- Comprobar que las modificaciones no afecten
  funcionalidades anteriores.

## 3. Entorno de pruebas

| Componente | Entorno |
|---|---|
| Sistema operativo | Windows |
| Backend | Python y Flask |
| Base de datos | MySQL |
| Administración SQL | MySQL Workbench |
| Editor | Visual Studio Code |
| Dirección local | http://127.0.0.1:5000 |
| Datos | Registros ficticios |

## 4. Clasificación de resultados

| Estado | Descripción |
|---|---|
| Pendiente | La prueba todavía no fue registrada. |
| Aprobada | El resultado coincide con el esperado. |
| Fallida | El resultado no coincide con el esperado. |
| Bloqueada | No se puede realizar por una dependencia. |
| No aplica | La prueba no corresponde a la configuración actual. |

Los resultados deben actualizarse
después de realizar cada comprobación.

## 5. Pruebas de autenticación

| ID | Caso | Resultado esperado | Estado |
|---|---|---|---|
| AUTH-01 | Login válido de estudiante. | Acceso al portal estudiante. | Pendiente |
| AUTH-02 | Login válido de profesor. | Acceso al portal profesor. | Pendiente |
| AUTH-03 | Login válido de administrador. | Acceso al portal administrador. | Pendiente |
| AUTH-04 | Contraseña incorrecta. | Mostrar mensaje de error. | Pendiente |
| AUTH-05 | Correo inexistente. | Rechazar autenticación. | Pendiente |
| AUTH-06 | Cuenta desactivada. | Impedir inicio de sesión. | Pendiente |
| AUTH-07 | Cerrar sesión. | Invalidar la sesión actual. | Pendiente |
| AUTH-08 | Acceder sin autenticación. | Redirigir al login. | Pendiente |

## 6. Pruebas del portal del estudiante

| ID | Caso | Resultado esperado | Estado |
|---|---|---|---|
| EST-01 | Consultar perfil. | Mostrar información propia. | Pendiente |
| EST-02 | Consultar calificaciones. | Mostrar notas correspondientes. | Pendiente |
| EST-03 | Consultar promedios. | Mostrar cálculos correctos. | Pendiente |
| EST-04 | Consultar horarios. | Mostrar horarios del curso. | Pendiente |
| EST-05 | Consultar asistencias. | Mostrar registros propios. | Pendiente |
| EST-06 | Consultar evaluaciones. | Mostrar evaluaciones correspondientes. | Pendiente |
| EST-07 | Consultar trabajos. | Mostrar actividades asignadas. | Pendiente |
| EST-08 | Cambiar ciclo lectivo. | Mostrar información del ciclo seleccionado. | Pendiente |
| EST-09 | Consultar estadísticas. | Mostrar indicadores propios. | Pendiente |

## 7. Pruebas del portal del profesor

| ID | Caso | Resultado esperado | Estado |
|---|---|---|---|
| PRO-01 | Consultar cursos. | Mostrar asignaciones propias. | Pendiente |
| PRO-02 | Consultar estudiantes. | Mostrar estudiantes del curso seleccionado. | Pendiente |
| PRO-03 | Consultar horarios. | Mostrar horarios correspondientes. | Pendiente |
| PRO-04 | Crear evaluación válida. | Guardar la evaluación. | Pendiente |
| PRO-05 | Crear evaluación fuera del período. | Rechazar la operación. | Pendiente |
| PRO-06 | Cargar calificación válida. | Guardar la nota. | Pendiente |
| PRO-07 | Cargar nota inferior a 1. | Rechazar la nota. | Pendiente |
| PRO-08 | Cargar nota superior a 10. | Rechazar la nota. | Pendiente |
| PRO-09 | Registrar nota duplicada. | Evitar el registro duplicado. | Pendiente |
| PRO-10 | Modificar una calificación propia. | Actualizar la nota. | Pendiente |
| PRO-11 | Publicar un trabajo. | Registrar la actividad. | Pendiente |
| PRO-12 | Consultar estadísticas. | Mostrar información autorizada. | Pendiente |

## 8. Pruebas del administrador

| ID | Caso | Resultado esperado | Estado |
|---|---|---|---|
| ADM-01 | Crear estudiante. | Registrar sus datos. | Pendiente |
| ADM-02 | Modificar estudiante. | Actualizar sus datos. | Pendiente |
| ADM-03 | Crear profesor. | Registrar sus datos. | Pendiente |
| ADM-04 | Modificar profesor. | Actualizar sus datos. | Pendiente |
| ADM-05 | Crear materia. | Registrar nombre y descripción. | Pendiente |
| ADM-06 | Modificar materia. | Actualizar la información. | Pendiente |
| ADM-07 | Crear curso. | Registrar el curso. | Pendiente |
| ADM-08 | Crear inscripción. | Relacionar estudiante, curso y ciclo. | Pendiente |
| ADM-09 | Crear asignación. | Relacionar profesor, materia y curso. | Pendiente |
| ADM-10 | Crear ciclo lectivo. | Registrar el nuevo ciclo. | Pendiente |
| ADM-11 | Crear período válido. | Registrar el período. | Pendiente |
| ADM-12 | Crear usuario. | Registrar la cuenta y el rol. | Pendiente |
| ADM-13 | Desactivar usuario. | Impedir su acceso. | Pendiente |
| ADM-14 | Reactivar usuario. | Habilitar nuevamente su acceso. | Pendiente |
| ADM-15 | Desactivar cuenta propia. | Rechazar la operación. | Pendiente |
| ADM-16 | Consultar estadísticas generales. | Mostrar indicadores institucionales. | Pendiente |
| ADM-17 | Buscar registros. | Filtrar correctamente los resultados. | Pendiente |

## 9. Pruebas de asistencias

| ID | Caso | Resultado esperado | Estado |
|---|---|---|---|
| ASI-01 | Seleccionar curso y fecha. | Mostrar estudiantes correspondientes. | Pendiente |
| ASI-02 | Marcar presente. | Guardar el estado. | Pendiente |
| ASI-03 | Marcar ausente. | Guardar el estado. | Pendiente |
| ASI-04 | Marcar tarde. | Guardar el estado. | Pendiente |
| ASI-05 | Marcar justificado. | Guardar el estado. | Pendiente |
| ASI-06 | Marcar todos presentes. | Actualizar los selectores. | Pendiente |
| ASI-07 | Modificar asistencia. | Actualizar el registro existente. | Pendiente |
| ASI-08 | Registrar una fecha futura. | Rechazar la operación. | Pendiente |
| ASI-09 | Consultar asistencia desde estudiante. | Mostrar el registro actualizado. | Pendiente |

## 10. Pruebas de horarios

| ID | Caso | Resultado esperado | Estado |
|---|---|---|---|
| HOR-01 | Crear horario válido. | Guardar el horario. | Pendiente |
| HOR-02 | Hora final anterior a la inicial. | Rechazar el horario. | Pendiente |
| HOR-03 | Superposición de profesor. | Informar el conflicto. | Pendiente |
| HOR-04 | Superposición de curso. | Informar el conflicto. | Pendiente |
| HOR-05 | Superposición de aula. | Informar el conflicto. | Pendiente |
| HOR-06 | Modificar horario. | Actualizar los datos. | Pendiente |
| HOR-07 | Eliminar horario de prueba. | Eliminar el registro seleccionado. | Pendiente |
| HOR-08 | Consultar desde estudiante. | Mostrar el horario actualizado. | Pendiente |
| HOR-09 | Consultar desde profesor. | Mostrar el horario actualizado. | Pendiente |

## 11. Pruebas de entregas

| ID | Caso | Resultado esperado | Estado |
|---|---|---|---|
| ENT-01 | Consultar trabajo publicado. | Mostrar el trabajo al estudiante. | Pendiente |
| ENT-02 | Entregar mediante HTTPS. | Guardar la entrega. | Pendiente |
| ENT-03 | Ingresar enlace inválido. | Rechazar el enlace. | Pendiente |
| ENT-04 | Actualizar entrega pendiente de revisión. | Modificar el enlace existente. | Pendiente |
| ENT-05 | Realizar entrega tardía. | Identificarla fuera de término. | Pendiente |
| ENT-06 | Consultar entrega desde profesor. | Mostrar la entrega registrada. | Pendiente |
| ENT-07 | Abrir trabajo. | Abrir el enlace externo. | Pendiente |
| ENT-08 | Marcar revisado. | Registrar fecha de revisión. | Pendiente |
| ENT-09 | Modificar entrega revisada. | Rechazar la modificación. | Pendiente |
| ENT-10 | Consultar estado desde estudiante. | Mostrar estado revisado. | Pendiente |
| ENT-11 | Filtrar trabajos por estado. | Mostrar resultados correspondientes. | Pendiente |

## 12. Pruebas de estadísticas

| ID | Caso | Resultado esperado | Estado |
|---|---|---|---|
| STA-01 | Consultar promedio general. | Coincidir con MySQL. | Pendiente |
| STA-02 | Consultar promedio por materia. | Mostrar agrupaciones correctas. | Pendiente |
| STA-03 | Consultar evolución mensual. | Mostrar valores ordenados por fecha. | Pendiente |
| STA-04 | Consultar porcentaje de asistencia. | Aplicar el criterio definido. | Pendiente |
| STA-05 | Consultar estados de entregas. | Mostrar cantidades correctas. | Pendiente |
| STA-06 | Cambiar ciclo lectivo. | Actualizar los gráficos. | Pendiente |
| STA-07 | Consultar ciclo sin registros. | Mostrar estado sin datos. | Pendiente |
| STA-08 | Consultar estudiantes por especialidad. | Mostrar cantidades correspondientes. | Pendiente |
| STA-09 | Consultar inscripciones por año. | Mostrar registros históricos. | Pendiente |

## 13. Pruebas de perfiles

| ID | Caso | Resultado esperado | Estado |
|---|---|---|---|
| PERF-01 | Consultar perfil estudiante. | Mostrar datos personales y académicos. | Pendiente |
| PERF-02 | Consultar perfil profesor. | Mostrar datos y asignaciones. | Pendiente |
| PERF-03 | Consultar perfil administrador. | Mostrar información de cuenta. | Pendiente |
| PERF-04 | Mostrar contraseña. | Cambiar visibilidad del campo. | Pendiente |
| PERF-05 | Ocultar contraseña. | Proteger visualmente el campo. | Pendiente |
| PERF-06 | Contraseña actual incorrecta. | Rechazar la actualización. | Pendiente |
| PERF-07 | Nueva contraseña demasiado corta. | Mostrar error de validación. | Pendiente |
| PERF-08 | Confirmación diferente. | Rechazar la actualización. | Pendiente |
| PERF-09 | Nueva contraseña igual a la actual. | Rechazar el cambio. | Pendiente |
| PERF-10 | Cambio válido de contraseña. | Actualizar el hash y cerrar la sesión. | Pendiente |
| PERF-11 | Acceder con contraseña anterior. | Rechazar autenticación. | Pendiente |
| PERF-12 | Acceder con nueva contraseña. | Permitir autenticación. | Pendiente |

## 14. Pruebas de seguridad

| ID | Caso | Resultado esperado | Estado |
|---|---|---|---|
| SEG-01 | Estudiante accede a ruta administrativa. | Error 403. | Pendiente |
| SEG-02 | Profesor accede a datos ajenos a su asignación. | Acceso rechazado. | Pendiente |
| SEG-03 | Enviar formulario sin CSRF válido. | Error 400. | Pendiente |
| SEG-04 | Superar límite de intentos con cuenta de prueba. | Error 429. | Pendiente |
| SEG-05 | Utilizar sesión vencida. | Solicitar nueva autenticación. | Pendiente |
| SEG-06 | Cambiar contraseña con otra sesión abierta. | Invalidar sesión anterior. | Pendiente |
| SEG-07 | Desactivar cuenta con sesión abierta. | Impedir nuevas operaciones. | Pendiente |
| SEG-08 | Consultar cookies de sesión. | Comprobar atributos configurados. | Pendiente |
| SEG-09 | Revisar variables privadas. | No exponer credenciales. | Pendiente |
| SEG-10 | Revisar páginas de error. | No exponer información interna. | Pendiente |
| SEG-11 | Revisar consultas parametrizadas. | Evitar concatenación insegura. | Pendiente |
| SEG-12 | Auditar dependencias. | Registrar resultados de auditoría. | Pendiente |

Las pruebas se realizan únicamente sobre
la aplicación local y cuentas ficticias autorizadas.

## 15. Pruebas de interfaz y responsive

| ID | Caso | Resultado esperado | Estado |
|---|---|---|---|
| UI-01 | Abrir página principal. | Mostrar diseño e ilustraciones. | Pendiente |
| UI-02 | Abrir login. | Mostrar correctamente el formulario. | Pendiente |
| UI-03 | Consultar dashboard. | Mostrar tarjetas organizadas. | Pendiente |
| UI-04 | Navegar entre secciones. | Identificar la sección activa. | Pendiente |
| UI-05 | Aplicar hover a botones. | Mostrar transición visual. | Pendiente |
| UI-06 | Abrir menú mobile. | Mostrar navegación desplegable. | Pendiente |
| UI-07 | Cerrar menú mobile. | Recuperar espacio de pantalla. | Pendiente |
| UI-08 | Consultar tablas administrativas. | Conservar toda la información. | Pendiente |
| UI-09 | Consultar botón Editar. | Mostrar texto completo sin cortes. | Pendiente |
| UI-10 | Consultar formularios mobile. | Campos adaptados al ancho. | Pendiente |
| UI-11 | Consultar gráficos mobile. | Mostrar información legible. | Pendiente |
| UI-12 | Navegar con teclado. | Indicadores de foco visibles. | Pendiente |
| UI-13 | Activar movimiento reducido. | Reducir animaciones. | Pendiente |
| UI-14 | Consultar página inexistente. | Mostrar página de error 404. | Pendiente |

## 16. Tamaños de pantalla de referencia

| Dispositivo | Resolución de prueba |
|---|---|
| Celular pequeño | 320 x 568 |
| Celular | 375 x 812 |
| Celular grande | 430 x 932 |
| Tablet | 768 x 1024 |
| Notebook | 1366 x 768 |
| Desktop | 1920 x 1080 |

Estas resoluciones representan tamaños
de referencia para realizar las pruebas.

Pueden simularse mediante las herramientas
de desarrollo del navegador.

## 17. Pruebas de base de datos

| ID | Caso | Resultado esperado | Estado |
|---|---|---|---|
| DB-01 | Establecer conexión. | Conexión correcta. | Pendiente |
| DB-02 | Consultar tablas. | Recuperar registros existentes. | Pendiente |
| DB-03 | Crear un registro válido. | Guardar los datos. | Pendiente |
| DB-04 | Modificar un registro válido. | Actualizar la información. | Pendiente |
| DB-05 | Comprobar claves foráneas. | Mantener integridad referencial. | Pendiente |
| DB-06 | Comprobar duplicados. | Respetar las restricciones correspondientes. | Pendiente |
| DB-07 | Comprobar copia de seguridad. | Generar archivo SQL de respaldo. | Realizada según reporte local |
| DB-08 | Restaurar respaldo en entorno de prueba. | Recuperar estructura y registros. | Pendiente |

## 18. Pruebas integrales

### 18.1. Evaluaciones y calificaciones

1. Iniciar sesión como profesor.
2. Crear una evaluación de prueba.
3. Registrar una calificación.
4. Cerrar sesión.
5. Iniciar sesión como estudiante correspondiente.
6. Consultar la nueva calificación.
7. Verificar el promedio.

Resultado esperado:

La calificación registrada debe aparecer
en el portal del estudiante correspondiente.

### 18.2. Trabajos y entregas

1. Iniciar sesión como profesor.
2. Publicar un trabajo práctico.
3. Iniciar sesión como estudiante.
4. Consultar el trabajo publicado.
5. Realizar una entrega.
6. Iniciar sesión como profesor.
7. Consultar la entrega.
8. Registrar la revisión.
9. Volver al portal del estudiante.
10. Comprobar el estado revisado.

Resultado esperado:

El trabajo debe recorrer correctamente
el flujo de publicación, entrega y revisión.

### 18.3. Horarios

1. Iniciar sesión como administrador.
2. Crear un horario válido.
3. Consultar el horario desde profesor.
4. Consultar el horario desde estudiante.

Resultado esperado:

Los usuarios autorizados deben visualizar
el horario actualizado.

### 18.4. Asistencias

1. Iniciar sesión como profesor.
2. Registrar una asistencia.
3. Iniciar sesión como estudiante.
4. Consultar el registro.
5. Consultar las estadísticas de asistencia.

Resultado esperado:

La asistencia registrada debe reflejarse
en los módulos correspondientes.

## 19. Registro de incidencias

Cada error detectado debe registrarse
para facilitar su resolución.

| Campo | Información |
|---|---|
| Identificador | Código del error. |
| Fecha | Fecha de detección. |
| Módulo | Sección afectada. |
| Descripción | Explicación del problema. |
| Pasos | Procedimiento para reproducirlo. |
| Resultado esperado | Comportamiento correcto. |
| Resultado obtenido | Comportamiento observado. |
| Prioridad | Baja, media, alta o crítica. |
| Estado | Pendiente, en revisión o resuelto. |

### Incidencias identificadas durante el desarrollo

| ID | Problema | Corrección aplicada | Verificación |
|---|---|---|---|
| INC-01 | Exportación sin tablas seleccionadas. | Seleccionar el esquema y todas sus tablas. | Exportación realizada según reporte local. |
| INC-02 | Botón Editar con texto cortado. | Ajustar ancho mínimo y white-space mediante CSS. | Pendiente de registrar comprobación. |
| INC-03 | Tablas demasiado anchas en mobile. | Adaptar tablas compatibles mediante CSS y JavaScript. | Pendiente de registrar comprobación. |
| INC-04 | Menú mobile demasiado extenso. | Agrupar opciones y limitar la altura del menú. | Pendiente de registrar comprobación. |

## 20. Resumen de resultados

El resultado definitivo debe completarse
después de ejecutar las pruebas.

| Indicador | Resultado |
|---|---|
| Pruebas aprobadas | Por completar. |
| Pruebas fallidas | Por completar. |
| Pruebas pendientes | Por completar. |
| Incidencias abiertas | Por completar. |
| Incidencias resueltas | Por completar. |

## 21. Criterios de aceptación

El sistema podrá considerarse listo
para su siguiente etapa cuando:

- Las funcionalidades principales estén verificadas.
- Los permisos de usuario funcionen correctamente.
- Las operaciones mantengan la integridad de los datos.
- No existan incidencias críticas abiertas.
- Las credenciales permanezcan protegidas.
- Las interfaces sean utilizables en los dispositivos objetivo.
- Exista una estrategia de respaldo y recuperación.
- Se haya revisado la configuración de producción.

## 22. Conclusión

Las pruebas permiten verificar que Academic Hub
cumpla con sus objetivos funcionales y técnicos.

La ejecución de casos de prueba debe repetirse
después de realizar modificaciones importantes.

La implementación de una funcionalidad
no equivale automáticamente a su validación.