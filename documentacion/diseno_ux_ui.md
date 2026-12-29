# Academic Hub

## Documentación de diseño UX/UI

**Documento:** Sistema de diseño y experiencia de usuario  
**Versión del documento:** 1.0  
**Producto:** Plataforma de gestión académica  

---

## 1. Introducción

Academic Hub es una plataforma educativa que busca
facilitar la organización y consulta de información
académica mediante una interfaz clara, accesible
y visualmente consistente.

El diseño combina elementos institucionales
con una estética educativa ilustrada.

La propuesta visual busca diferenciarse de
los sistemas administrativos tradicionales,
sin afectar la claridad de la información.

## 2. Problemática

La información académica puede encontrarse
distribuida entre diferentes herramientas,
documentos y medios de comunicación.

Esto dificulta la consulta de horarios,
calificaciones, asistencias y trabajos prácticos.

Academic Hub propone centralizar estas actividades
mediante una plataforma organizada por roles.

## 3. Objetivos de experiencia de usuario

- Facilitar el acceso a la información.
- Reducir la cantidad de pasos necesarios para realizar operaciones.
- Organizar las funcionalidades según las responsabilidades del usuario.
- Mantener una navegación clara y consistente.
- Facilitar la interpretación de datos académicos.
- Proporcionar mensajes de confirmación y error comprensibles.
- Adaptar las interfaces a diferentes tamaños de pantalla.

## 4. Usuarios objetivo

### Estudiantes

Necesitan consultar información académica,
organizar sus actividades y realizar entregas.

Sus principales necesidades contempladas son:

- Consultar calificaciones.
- Conocer sus horarios.
- Organizar fechas de evaluación.
- Consultar asistencias.
- Visualizar su rendimiento.
- Realizar entregas.

### Profesores

Necesitan administrar las actividades académicas
correspondientes a sus asignaciones.

Sus principales necesidades contempladas son:

- Consultar cursos y estudiantes.
- Registrar calificaciones.
- Registrar asistencias.
- Crear evaluaciones.
- Publicar trabajos.
- Revisar entregas.

### Administradores

Necesitan organizar los registros y recursos
académicos de la institución.

Sus principales necesidades contempladas son:

- Gestionar usuarios.
- Administrar registros institucionales.
- Organizar cursos y materias.
- Gestionar inscripciones.
- Organizar horarios.
- Consultar estadísticas generales.

Estos perfiles se definieron como parte del
planteamiento funcional del proyecto.

No representan resultados de entrevistas
o investigaciones con usuarios reales.

## 5. Identidad de marca

### Nombre

Academic Hub.

El nombre representa un espacio centralizado
de organización y gestión académica.

### Concepto

Una plataforma que conecta las diferentes
actividades educativas de la institución.

### Eslogan

Aprendé. Organizá. Conectá.

El eslogan representa tres funciones principales:

- Aprendé: acceso a información y actividades educativas.
- Organizá: administración de recursos y responsabilidades.
- Conectá: integración de estudiantes, profesores y administradores.

## 6. Logo

El logo combina un libro abierto y un birrete académico.

![Logo de Academic Hub](../frontend/static/img/logo.svg)

El libro representa el aprendizaje y el conocimiento.

El birrete representa la formación y el
recorrido académico.

El logo utiliza formas vectoriales SVG,
lo que permite adaptarlo a diferentes tamaños
sin perder calidad.

Se encuentra almacenado en:

```text
frontend/static/img/logo.svg
```

## 7. Paleta cromática

La identidad visual definitiva utiliza cinco
colores principales.

| Color | Código HEX | RGB |
|---|---|---|
| Burgundy | #6C0820 | 108, 8, 32 |
| Cherry Blossom Pink | #F2AEBC | 242, 174, 188 |
| Misty Rose | #F2DCDB | 242, 220, 219 |
| Silver Lake Blue | #5A86CB | 90, 134, 203 |
| Lapis Lazuli | #3D5D91 | 61, 93, 145 |

### 7.1. Burgundy

Color principal de identidad institucional.

Se utiliza en:

- Navegación lateral.
- Encabezados.
- Títulos.
- Iconografía.
- Elementos de marca.

### 7.2. Cherry Blossom Pink

Color de destaque y contraste.

Se utiliza en:

- Hover de navegación.
- Secciones activas.
- Etiquetas.
- Ilustraciones.
- Elementos secundarios.

### 7.3. Misty Rose

Color principal de fondo.

Se utiliza en:

- Fondo de los dashboards.
- Formularios de acceso.
- Componentes informativos.
- Fondos de iconos.
- Botones secundarios.

### 7.4. Silver Lake Blue

Color complementario de identidad.

Se utiliza en:

- Gráficos.
- Ilustraciones.
- Degradados.
- Elementos decorativos.
- Indicadores visuales.

### 7.5. Lapis Lazuli

Color utilizado para acciones principales.

Se utiliza en:

- Botones.
- Enlaces.
- Encabezados de tablas.
- Indicadores estadísticos.
- Banners informativos.

## 8. Colores complementarios

| Color | HEX | Aplicación |
|---|---|---|
| Blanco | #FFFFFF | Tarjetas y formularios. |
| Fondo suave | #FBF3F3 | Superficies secundarias. |
| Borde suave | #E5C9CE | Separadores y bordes. |
| Texto principal | #29242A | Contenido general. |
| Texto secundario | #695960 | Descripciones y etiquetas. |

## 9. Colores semánticos

Los colores semánticos permiten identificar
estados sin depender exclusivamente
de la paleta institucional.

| Estado | Texto | Fondo |
|---|---|---|
| Éxito | #267342 | #E4F5E9 |
| Advertencia | #956211 | #FFF1D6 |
| Error | #AC3434 | #FCE5E5 |

Los estados deben acompañarse mediante
etiquetas textuales.

El color no debe ser el único recurso
utilizado para transmitir información.

## 10. Tipografía

La familia tipográfica definida en el CSS es Inter.

Se utiliza Arial como alternativa cuando
Inter no se encuentra disponible.

```css
font-family: 'Inter', Arial, sans-serif;
```

### Jerarquía tipográfica

| Elemento | Características |
|---|---|
| Título principal | Mayor tamaño y peso visual. |
| Título secundario | Identificación de secciones. |
| Título de tarjeta | Identificación de componentes. |
| Texto principal | Información y descripciones. |
| Texto secundario | Ayudas, etiquetas y aclaraciones. |
| Datos estadísticos | Valores destacados de gran tamaño. |

La tipografía se adapta a diferentes
tamaños de pantalla.

## 11. Iconografía

La iconografía utiliza una estética educativa
de contornos gruesos y formas ilustradas.

Los iconos principales incluyen:

- Mochila escolar.
- Diploma.
- Lápiz y regla.
- Globo terráqueo.
- Material de laboratorio.
- Computadora educativa.
- Calendario.
- Libro.
- Edificio escolar.
- Evaluaciones.
- Estadísticas.
- Perfil de usuario.

Los iconos se implementan mediante SVG.

La plantilla reutilizable se encuentra en:

```text
frontend/templates/componentes/iconos.html
```

Los iconos utilizan colores adaptables
mediante la propiedad currentColor.

## 12. Sistema de diseño

El sistema de diseño centraliza las
decisiones visuales de la aplicación.

Se encuentra principalmente en:

```text
frontend/static/css/sistema-diseno.css
```

### 12.1. Variables cromáticas

```css
:root {
    --burgundy: #6C0820;
    --cherry-blossom: #F2AEBC;
    --misty-rose: #F2DCDB;
    --silver-lake: #5A86CB;
    --lapis-lazuli: #3D5D91;
}
```

### 12.2. Espaciados

| Variable | Valor |
|---|---|
| space-xs | 8px |
| space-sm | 12px |
| space-md | 20px |
| space-lg | 30px |
| space-xl | 48px |

### 12.3. Bordes

| Variable | Valor |
|---|---|
| radius-sm | 8px |
| radius-md | 14px |
| radius-lg | 22px |

### 12.4. Sombras

Las sombras suaves permiten diferenciar
las tarjetas del fondo general.

Se utiliza una sombra más marcada
durante determinadas interacciones hover.

### 12.5. Transiciones

La duración general de las transiciones
es de aproximadamente 0.3 segundos.

Las animaciones específicas pueden utilizar
duraciones diferentes según su función.

## 13. Componentes de interfaz

### 13.1. Botones principales

Representan las acciones más importantes.

Utilizan Lapis Lazuli como fondo
y texto blanco.

Ejemplos:

- Iniciar sesión.
- Guardar.
- Publicar trabajo.
- Registrar asistencia.
- Consultar estadísticas.

### 13.2. Botones secundarios

Se utilizan para operaciones complementarias.

Utilizan fondos claros y texto Burgundy.

Ejemplos:

- Editar.
- Cancelar.
- Volver.
- Abrir trabajo.

Los botones deben conservar etiquetas completas
y evitar divisiones de palabras que dificulten
su interpretación.

### 13.3. Tarjetas

Se utilizan para organizar información,
indicadores y accesos rápidos.

Características:

- Fondo blanco.
- Bordes redondeados.
- Sombras suaves.
- Títulos destacados.
- Iconografía educativa cuando corresponde.
- Hover con elevación visual.

### 13.4. Formularios

Los formularios mantienen una estructura
consistente entre los módulos.

Incluyen:

- Etiquetas visibles.
- Campos de entrada.
- Selectores.
- Textos de ayuda.
- Botones de confirmación.
- Mensajes de validación.

### 13.5. Tablas

Las tablas presentan registros académicos
y administrativos.

Los encabezados utilizan Lapis Lazuli.

Las filas presentan separadores suaves
y estados hover.

En pantallas pequeñas, las tablas compatibles
se transforman en tarjetas.

Cada dato conserva la etiqueta correspondiente.

### 13.6. Mensajes

Los mensajes comunican el resultado
de las operaciones realizadas.

Pueden representar:

- Confirmaciones.
- Errores.
- Advertencias.
- Estados sin información.

### 13.7. Gráficos

Se utilizan gráficos de barras,
gráficos circulares y gráficos de líneas.

Permiten representar:

- Promedios por materia.
- Evolución de calificaciones.
- Distribución de asistencias.
- Estados de entregas.
- Rendimiento por curso.
- Inscripciones por año.
- Estudiantes por especialidad.

Los gráficos se generan mediante JavaScript,
CSS y SVG, utilizando datos de MySQL.

## 14. Arquitectura de información

```mermaid
flowchart TD
    A[Academic Hub] --> B[Pagina principal]
    B --> C[Inicio de sesion]
    C --> D[Portal estudiante]
    C --> E[Portal profesor]
    C --> F[Portal administrador]

    D --> D1[Actividad academica]
    D --> D2[Estadisticas]
    D --> D3[Perfil]

    E --> E1[Organizacion academica]
    E --> E2[Gestion academica]
    E --> E3[Estadisticas]
    E --> E4[Perfil]

    F --> F1[Gestion institucional]
    F --> F2[Organizacion academica]
    F --> F3[Estadisticas]
    F --> F4[Perfil]
```

## 15. Navegación

Los tres portales comparten una estructura
de navegación lateral.

Las opciones se agrupan según su finalidad.

### General

- Inicio.
- Estadísticas.

### Gestión institucional o académica

Incluye las funcionalidades específicas
de cada tipo de usuario.

### Configuración

- Mi perfil.
- Cerrar sesión.

La sección activa se identifica mediante
un fondo Cherry Blossom Pink y texto Burgundy.

En dispositivos móviles, el menú puede
expandirse mediante un botón hamburguesa.

## 16. Flujos de usuario

### 16.1. Entrega de un trabajo

```mermaid
flowchart TD
    A[Inicio de sesion] --> B[Portal estudiante]
    B --> C[Mis entregas]
    C --> D[Seleccionar trabajo]
    D --> E[Ingresar enlace]
    E --> F{Enlace valido}
    F -->|No| E
    F -->|Si| G[Confirmar entrega]
    G --> H[Trabajo entregado]
    H --> I[Revision del profesor]
    I --> J[Trabajo revisado]
```

### 16.2. Carga de una calificación

```mermaid
flowchart TD
    A[Portal profesor] --> B[Cargar calificaciones]
    B --> C[Seleccionar asignacion]
    C --> D[Seleccionar estudiante]
    D --> E[Seleccionar evaluacion]
    E --> F[Ingresar nota]
    F --> G{Datos validos}
    G -->|No| F
    G -->|Si| H[Guardar calificacion]
```

### 16.3. Creación de un horario

```mermaid
flowchart TD
    A[Portal administrador] --> B[Horarios]
    B --> C[Nuevo horario]
    C --> D[Seleccionar asignacion]
    D --> E[Completar dia horas y aula]
    E --> F{Existe superposicion}
    F -->|Si| E
    F -->|No| G[Guardar horario]
```

## 17. Página principal

La página principal presenta:

- Identidad de Academic Hub.
- Propuesta de valor.
- Eslogan.
- Ilustraciones educativas.
- Acceso al inicio de sesión.
- Presentación de funcionalidades.
- Presentación de los tres portales.

Busca ofrecer una introducción clara
antes de ingresar a la aplicación.

## 18. Diseño del login

El inicio de sesión utiliza una distribución
en dos paneles para pantallas grandes.

El primer panel presenta la identidad visual
y las ilustraciones educativas.

El segundo panel contiene el formulario.

El formulario permite:

- Ingresar el correo.
- Ingresar la contraseña.
- Mostrar u ocultar la contraseña.
- Visualizar mensajes de error.
- Regresar a la página principal.

En celulares, ambos paneles se organizan
verticalmente.

## 19. Diseño responsive

Se utilizan Media Queries, Flexbox y CSS Grid
para adaptar las interfaces.

Los principales puntos de adaptación
incluyen:

| Ancho de pantalla | Adaptación |
|---|---|
| Hasta 1250px | Reorganización de tarjetas. |
| Hasta 1000px | Ajuste de navegación y contenidos. |
| Hasta 768px | Menú hamburguesa y diseño mobile. |
| Hasta 480px | Componentes en una sola columna. |

Otros módulos poseen puntos de adaptación
específicos según sus necesidades.

El diseño responsive busca conservar
la misma información y funcionalidad,
modificando únicamente su distribución.

## 20. Microinteracciones

Las microinteracciones aportan información
sobre las acciones realizadas.

Entre ellas:

- Hover de botones.
- Hover de navegación.
- Elevación de tarjetas.
- Animación de iconos.
- Transformación del menú hamburguesa.
- Animación de gráficos.
- Indicador de longitud de contraseña.
- Mensajes de confirmación.
- Filtros interactivos.
- Búsqueda de registros.

## 21. Accesibilidad

El diseño contempla medidas como:

- Etiquetas asociadas a campos.
- Textos alternativos en imágenes.
- Indicadores de foco.
- Navegación mediante teclado.
- Estados acompañados por texto.
- Atributos ARIA.
- Jerarquías de títulos.
- Adaptación a movimiento reducido.
- Uso de contrastes entre texto y fondo.

Estas medidas representan criterios
de implementación.

No constituyen una certificación de
cumplimiento completo de WCAG.

Se requiere una evaluación de accesibilidad
para verificar su cumplimiento.

## 22. Páginas de error

Las páginas de error conservan la
identidad visual de Academic Hub.

Incluyen:

- Logo.
- Ilustración educativa.
- Código de error.
- Título.
- Mensaje explicativo.
- Acceso de regreso a la aplicación.

## 23. Evaluación y mejoras futuras

Se propone realizar:

- Pruebas de usabilidad con usuarios.
- Evaluación de contraste cromático.
- Pruebas con lectores de pantalla.
- Pruebas en diferentes navegadores.
- Validación en distintos dispositivos.
- Evaluación de navegación mediante teclado.
- Optimización de formularios extensos.
- Revisión de gráficos en pantallas pequeñas.

## 24. Conclusión

La identidad visual de Academic Hub combina
una estética educativa ilustrada con
componentes funcionales de gestión académica.

El sistema de diseño permite mantener
consistencia entre los diferentes portales
y facilita futuras modificaciones visuales.

La experiencia de usuario se orienta hacia
la claridad, la organización y el acceso
a las funcionalidades académicas.