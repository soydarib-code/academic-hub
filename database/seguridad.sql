USE academic_hub;

-- Registro de intentos de inicio de sesion

CREATE TABLE IF NOT EXISTS intentos_login (

    clave CHAR(64) PRIMARY KEY,

    intentos INT UNSIGNED NOT NULL DEFAULT 0,

    expira_en DATETIME NOT NULL,

    INDEX idx_expiracion (expira_en)

);