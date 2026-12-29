document.addEventListener("DOMContentLoaded", function () {

    // ==========================================
    // MOSTRAR CONTRASENA DEL LOGIN
    // ==========================================

    var botonContrasena = document.getElementById(
        "mostrarContrasenaLogin"
    );

    var campoContrasena = document.getElementById(
        "contrasena"
    );

    if (botonContrasena && campoContrasena) {

        botonContrasena.addEventListener("click", function () {

            var mostrar = campoContrasena.type === "password";

            campoContrasena.type = mostrar
                ? "text"
                : "password";

            botonContrasena.textContent = mostrar
                ? "Ocultar"
                : "Mostrar";

            botonContrasena.setAttribute(
                "aria-pressed",
                mostrar ? "true" : "false"
            );

        });

    }


    // ==========================================
    // COMPROBAR SI ESTAMOS EN UN PORTAL
    // ==========================================

    var portal = document.querySelector(
        ".nueva-interfaz.dashboard"
    );

    if (!portal) {

        return;

    }


    // ==========================================
    // NOMBRE DE LA SECCION ACTUAL
    // ==========================================

    var seccionActual = document.getElementById(
        "seccionActual"
    );

    var enlaceActivo = document.querySelector(
        ".enlace-navegacion.enlace-activo"
    );

    var tituloPagina = document.querySelector(
        ".contenido h1"
    );

    if (seccionActual) {

        if (enlaceActivo) {

            seccionActual.textContent =
                enlaceActivo.textContent.trim();

        } else if (tituloPagina) {

            seccionActual.textContent =
                tituloPagina.textContent.trim();

        }

    }


    // ==========================================
    // INCORPORAR ICONOS A LAS TARJETAS
    // ==========================================

    var enlacesMenu = document.querySelectorAll(
        ".enlace-navegacion"
    );

    var tarjetas = document.querySelectorAll(
        ".tarjetas-dashboard a.tarjeta"
    );

    function obtenerRuta(enlace) {

        var url = new URL(
            enlace.href,
            window.location.origin
        );

        var parametros = url.searchParams.get("seccion");

        return url.pathname +
            (parametros ? "?seccion=" + parametros : "");

    }

    for (var i = 0; i < tarjetas.length; i++) {

        var tarjeta = tarjetas[i];

        if (tarjeta.querySelector(".icono-tarjeta")) {

            continue;

        }

        var rutaTarjeta = obtenerRuta(tarjeta);

        var iconoEncontrado = null;

        for (var j = 0; j < enlacesMenu.length; j++) {

            if (
                obtenerRuta(enlacesMenu[j]) === rutaTarjeta
            ) {

                iconoEncontrado = enlacesMenu[j].querySelector(
                    ".icono-ui"
                );

                break;

            }

        }

        if (iconoEncontrado) {

            var contenedorIcono = document.createElement(
                "div"
            );

            contenedorIcono.className = "icono-tarjeta";

            var nuevoIcono = iconoEncontrado.cloneNode(true);

            nuevoIcono.setAttribute("aria-hidden", "true");

            contenedorIcono.appendChild(nuevoIcono);

            tarjeta.prepend(contenedorIcono);

        }

    }


    // ==========================================
    // BANNER DE BIENVENIDA
    // ==========================================

    var rutasInicio = [
        "/estudiante",
        "/profesor",
        "/administrador"
    ];

    var rutaActual = window.location.pathname.replace(
        /\/$/,
        ""
    );

    if (rutasInicio.includes(rutaActual)) {

        var contenido = document.querySelector(".contenido");

        var titulo = contenido.querySelector("h1");

        if (
            titulo &&
            titulo.parentElement === contenido &&
            !contenido.querySelector(".banner-bienvenida")
        ) {

            var descripcion = titulo.nextElementSibling;

            var banner = document.createElement("section");

            banner.className = "banner-bienvenida";

            var bannerTexto = document.createElement("div");

            var etiqueta = document.createElement("span");

            etiqueta.className = "banner-etiqueta";

            etiqueta.textContent = "Tu espacio académico";

            bannerTexto.appendChild(etiqueta);

            titulo.before(banner);

            bannerTexto.appendChild(titulo);

            if (
                descripcion &&
                descripcion.tagName === "P"
            ) {

                bannerTexto.appendChild(descripcion);

            }

            banner.appendChild(bannerTexto);

            var ilustracion = document.createElement("div");

            ilustracion.className = "banner-ilustracion";

            ilustracion.setAttribute("aria-hidden", "true");

            var logoOriginal = document.querySelector(
                ".marca-logo img"
            );

            if (logoOriginal) {

                var logo = logoOriginal.cloneNode(true);

                logo.alt = "";

                ilustracion.appendChild(logo);

                banner.appendChild(ilustracion);

            }

        }

    }


    // ==========================================
    // ADAPTAR TABLAS GENERALES A MOBILE
    // ==========================================

    var tablas = document.querySelectorAll(
        ".contenido .tabla-responsive table"
    );

    for (var t = 0; t < tablas.length; t++) {

        var tabla = tablas[t];


        // Las tablas especializadas ya poseen
        // su propio comportamiento responsive.

        if (
            tabla.classList.contains("tabla-asistencias") ||
            tabla.classList.contains("tabla-horarios") ||
            tabla.classList.contains("tabla-entregas")
        ) {

            continue;

        }


        // No modificar tablas complejas con
        // encabezados de varias filas.

        if (
            !tabla.tHead ||
            tabla.tHead.rows.length !== 1
        ) {

            continue;

        }

        var encabezados = tabla.querySelectorAll(
            "thead th"
        );

        if (encabezados.length === 0) {

            continue;

        }

        var encabezadoComplejo = Array.from(
            encabezados
        ).some(function (encabezado) {

            return encabezado.colSpan > 1 ||
                   encabezado.rowSpan > 1;

        });

        if (encabezadoComplejo) {

            continue;

        }

        var etiquetas = [];

        for (var h = 0; h < encabezados.length; h++) {

            etiquetas.push(
                encabezados[h].textContent.trim()
            );

        }

        var filas = tabla.querySelectorAll("tbody tr");

        var filasComplejas = Array.from(filas).some(
            function (fila) {

                return Array.from(fila.cells).some(
                    function (celda) {

                        return celda.rowSpan > 1 ||
                            (
                                celda.colSpan > 1 &&
                                fila.cells.length > 1
                            );

                    }
                );

            }
        );

        if (filasComplejas) {

            continue;

        }

        for (var f = 0; f < filas.length; f++) {

            var celdas = filas[f].querySelectorAll("td");

            for (var c = 0; c < celdas.length; c++) {

                if (celdas[c].colSpan > 1) {

                    continue;

                }

                var etiquetaCelda = etiquetas[c] || "";

                celdas[c].setAttribute(
                    "data-label",
                    etiquetaCelda
                );

                if (
                    /acci[oó]n|editar|opciones/i.test(
                        etiquetaCelda
                    )
                ) {

                    celdas[c].classList.add(
                        "acciones-mobile"
                    );

                }

            }

        }

        tabla.classList.add("tabla-mobile");

        var contenedorTabla = tabla.closest(
            ".tabla-responsive"
        );

        if (contenedorTabla) {

            contenedorTabla.classList.add(
                "contenedor-tabla-mobile"
            );

        }

    }

});