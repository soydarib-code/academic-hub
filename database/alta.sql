CREATE DATABASE academic_hub;

USE academic_hub;

CREATE TABLE especialidades (
    id_especialidad INT AUTO_INCREMENT,
    nombre VARCHAR(100) NOT NULL,
    descripcion VARCHAR(255),
    PRIMARY KEY (id_especialidad)
);

CREATE TABLE estudiantes (
    id_estudiante INT AUTO_INCREMENT,
    nombre VARCHAR(50) NOT NULL,
    apellido VARCHAR(50) NOT NULL,
    fecha_nacimiento DATE NOT NULL,
    correo VARCHAR(150) UNIQUE,
    PRIMARY KEY (id_estudiante)
);

CREATE TABLE profesores (
    id_profesor INT AUTO_INCREMENT,
    nombre VARCHAR(50) NOT NULL,
    apellido VARCHAR(50) NOT NULL,
    correo VARCHAR(150) UNIQUE,
    PRIMARY KEY (id_profesor)
);

CREATE TABLE ciclos_lectivos (
    id_ciclo INT AUTO_INCREMENT,
    anio YEAR NOT NULL UNIQUE,
    fecha_inicio DATE NOT NULL,
    fecha_fin DATE NOT NULL,
    PRIMARY KEY (id_ciclo)
);

CREATE TABLE materias (
    id_materia INT AUTO_INCREMENT,
    nombre VARCHAR(100) NOT NULL,
    descripcion VARCHAR(255),
    PRIMARY KEY (id_materia)
);

CREATE TABLE cursos (
    id_curso INT AUTO_INCREMENT,
    anio INT NOT NULL,
    division VARCHAR(5) NOT NULL,
    id_especialidad INT,
    PRIMARY KEY (id_curso),
    FOREIGN KEY (id_especialidad)
        REFERENCES especialidades(id_especialidad)
);

CREATE TABLE periodos (
    id_periodo INT AUTO_INCREMENT,
    id_ciclo INT NOT NULL,
    nombre VARCHAR(50) NOT NULL,
    fecha_inicio DATE NOT NULL,
    fecha_fin DATE NOT NULL,
    PRIMARY KEY (id_periodo),
    FOREIGN KEY (id_ciclo)
        REFERENCES ciclos_lectivos(id_ciclo)
);

CREATE TABLE inscripciones (
    id_inscripcion INT AUTO_INCREMENT,
    id_estudiante INT NOT NULL,
    id_curso INT NOT NULL,
    id_ciclo INT NOT NULL,
    fecha_inscripcion DATE NOT NULL,
    estado VARCHAR(20) DEFAULT 'Activo',
    PRIMARY KEY (id_inscripcion),
    FOREIGN KEY (id_estudiante)
        REFERENCES estudiantes(id_estudiante),
    FOREIGN KEY (id_curso)
        REFERENCES cursos(id_curso),
    FOREIGN KEY (id_ciclo)
        REFERENCES ciclos_lectivos(id_ciclo),
    UNIQUE (id_estudiante, id_ciclo)
);

CREATE TABLE asignaciones (
    id_asignacion INT AUTO_INCREMENT,
    id_profesor INT NOT NULL,
    id_materia INT NOT NULL,
    id_curso INT NOT NULL,
    id_ciclo INT NOT NULL,
    PRIMARY KEY (id_asignacion),
    FOREIGN KEY (id_profesor)
        REFERENCES profesores(id_profesor),
    FOREIGN KEY (id_materia)
        REFERENCES materias(id_materia),
    FOREIGN KEY (id_curso)
        REFERENCES cursos(id_curso),
    FOREIGN KEY (id_ciclo)
        REFERENCES ciclos_lectivos(id_ciclo),
    UNIQUE (id_materia, id_curso, id_ciclo)
);

CREATE TABLE tipos_evaluacion (
    id_tipo INT AUTO_INCREMENT,
    nombre VARCHAR(50) NOT NULL UNIQUE,
    descripcion VARCHAR(255),
    PRIMARY KEY (id_tipo)
);

CREATE TABLE evaluaciones (
    id_evaluacion INT AUTO_INCREMENT,
    id_asignacion INT NOT NULL,
    id_periodo INT NOT NULL,
    id_tipo INT NOT NULL,
    titulo VARCHAR(100) NOT NULL,
    descripcion VARCHAR(255),
    fecha DATE NOT NULL,
    PRIMARY KEY (id_evaluacion),
    FOREIGN KEY (id_asignacion)
        REFERENCES asignaciones(id_asignacion),
    FOREIGN KEY (id_periodo)
        REFERENCES periodos(id_periodo),
    FOREIGN KEY (id_tipo)
        REFERENCES tipos_evaluacion(id_tipo)
);

CREATE TABLE calificaciones (
    id_calificacion INT AUTO_INCREMENT,
    id_inscripcion INT NOT NULL,
    id_evaluacion INT NOT NULL,
    nota DECIMAL(4,2) NOT NULL,
    observaciones VARCHAR(255),
    PRIMARY KEY (id_calificacion),
    FOREIGN KEY (id_inscripcion)
        REFERENCES inscripciones(id_inscripcion),
    FOREIGN KEY (id_evaluacion)
        REFERENCES evaluaciones(id_evaluacion),
    CHECK (nota BETWEEN 1 AND 10),
    UNIQUE (id_inscripcion, id_evaluacion)
);

CREATE TABLE asistencias (
    id_asistencia INT AUTO_INCREMENT,
    id_inscripcion INT NOT NULL,
    fecha DATE NOT NULL,
    estado ENUM(
        'Presente',
        'Ausente',
        'Tarde',
        'Justificado'
    ) NOT NULL,
    observaciones VARCHAR(255),
    PRIMARY KEY (id_asistencia),
    FOREIGN KEY (id_inscripcion)
        REFERENCES inscripciones(id_inscripcion),
    UNIQUE (id_inscripcion, fecha)
);

CREATE TABLE horarios (
    id_horario INT AUTO_INCREMENT,
    id_asignacion INT NOT NULL,
    dia ENUM(
        'Lunes',
        'Martes',
        'Miercoles',
        'Jueves',
        'Viernes'
    ) NOT NULL,
    hora_inicio TIME NOT NULL,
    hora_fin TIME NOT NULL,
    aula VARCHAR(20),
    PRIMARY KEY (id_horario),
    FOREIGN KEY (id_asignacion)
        REFERENCES asignaciones(id_asignacion),
    CHECK (hora_fin > hora_inicio)
);

CREATE TABLE tareas (
    id_tarea INT AUTO_INCREMENT,
    id_asignacion INT NOT NULL,
    titulo VARCHAR(100) NOT NULL,
    descripcion TEXT,
    fecha_publicacion DATE NOT NULL,
    fecha_entrega DATE NOT NULL,
    PRIMARY KEY (id_tarea),
    FOREIGN KEY (id_asignacion)
        REFERENCES asignaciones(id_asignacion),
    CHECK (fecha_entrega >= fecha_publicacion)
);

CREATE TABLE entregas (
    id_entrega INT AUTO_INCREMENT,
    id_tarea INT NOT NULL,
    id_inscripcion INT NOT NULL,
    fecha_entrega DATE,
    estado ENUM(
        'Pendiente',
        'Entregado',
        'Fuera de termino'
    ) DEFAULT 'Pendiente',
    PRIMARY KEY (id_entrega),
    FOREIGN KEY (id_tarea)
        REFERENCES tareas(id_tarea),
    FOREIGN KEY (id_inscripcion)
        REFERENCES inscripciones(id_inscripcion),
    UNIQUE (id_tarea, id_inscripcion)
);

CREATE TABLE roles (
    id_rol INT AUTO_INCREMENT,
    nombre VARCHAR(50) NOT NULL UNIQUE,
    descripcion VARCHAR(255),
    PRIMARY KEY (id_rol)
);

CREATE TABLE usuarios (
    id_usuario INT AUTO_INCREMENT,
    id_rol INT NOT NULL,
    id_estudiante INT UNIQUE,
    id_profesor INT UNIQUE,
    correo VARCHAR(150) NOT NULL UNIQUE,
    contrasena_hash VARCHAR(255) NOT NULL,
    activo BOOLEAN DEFAULT TRUE,
    PRIMARY KEY (id_usuario),
    FOREIGN KEY (id_rol)
        REFERENCES roles(id_rol),
    FOREIGN KEY (id_estudiante)
        REFERENCES estudiantes(id_estudiante),
    FOREIGN KEY (id_profesor)
        REFERENCES profesores(id_profesor),
    CHECK (
        id_estudiante IS NULL
        OR id_profesor IS NULL
    )
);