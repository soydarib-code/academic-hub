document.addEventListener("DOMContentLoaded", function () {

    var elementoDatos = document.getElementById(
        "datosEstadisticas"
    );

    if (!elementoDatos) {

        return;

    }

    var datos = JSON.parse(elementoDatos.textContent);

    var colores = [
        "#3D5D91",
        "#5A86CB",
        "#F2AEBC",
        "#3D5D91",
        "#459c72",
        "#d5a34d",
        "#c76363"
    ];


    // ==========================================
    // MENSAJE SIN DATOS
    // ==========================================

    function sinDatos(contenedor) {

        var mensaje = document.createElement("p");

        mensaje.className = "grafico-sin-datos";

        mensaje.textContent =
            "No hay datos registrados para este ciclo lectivo.";

        contenedor.appendChild(mensaje);

    }


    // ==========================================
    // FORMATEAR NUMEROS
    // ==========================================

    function formatearNumero(valor) {

        return Number(valor).toLocaleString("es-AR", {
            maximumFractionDigits: 2
        });

    }


    // ==========================================
    // GRAFICOS DE BARRAS
    // ==========================================

    function crearBarras(id, informacion, maximo) {

        var contenedor = document.getElementById(id);

        if (!contenedor || !informacion) {

            return;

        }

        if (informacion.valores.length === 0) {

            sinDatos(contenedor);

            return;

        }

        var limite = maximo || Math.max(
            1,
            ...informacion.valores
        );

        for (
            var i = 0;
            i < informacion.etiquetas.length;
            i++
        ) {

            var fila = document.createElement("div");

            fila.className = "fila-grafico";

            var encabezado = document.createElement("div");

            encabezado.className = "encabezado-barra";

            var etiqueta = document.createElement("span");

            etiqueta.textContent =
                informacion.etiquetas[i];

            var valor = document.createElement("strong");

            valor.textContent = formatearNumero(
                informacion.valores[i]
            );

            encabezado.appendChild(etiqueta);

            encabezado.appendChild(valor);

            var fondo = document.createElement("div");

            fondo.className = "fondo-barra";

            var barra = document.createElement("div");

            barra.className = "barra-estadistica";

            barra.style.width = Math.min(
                100,
                informacion.valores[i] / limite * 100
            ) + "%";

            barra.style.backgroundColor =
                colores[i % colores.length];

            barra.title =
                informacion.etiquetas[i] +
                ": " +
                formatearNumero(informacion.valores[i]);

            fondo.appendChild(barra);

            fila.appendChild(encabezado);

            fila.appendChild(fondo);

            contenedor.appendChild(fila);

        }

    }


    // ==========================================
    // GRAFICOS CIRCULARES
    // ==========================================

    function crearCircular(id, informacion, paleta) {

        var contenedor = document.getElementById(id);

        if (!contenedor || !informacion) {

            return;

        }

        var total = informacion.valores.reduce(
            function (suma, valor) {

                return suma + valor;

            }, 0
        );

        if (total === 0) {

            sinDatos(contenedor);

            return;

        }

        var circular = document.createElement("div");

        circular.className = "grafico-circular";

        var centro = document.createElement("div");

        centro.className = "centro-circular";

        var cantidad = document.createElement("strong");

        cantidad.textContent = formatearNumero(total);

        var texto = document.createElement("span");

        texto.textContent = "Registros";

        centro.appendChild(cantidad);

        centro.appendChild(texto);

        circular.appendChild(centro);

        var leyenda = document.createElement("div");

        leyenda.className = "leyenda-grafico";

        var segmentos = [];

        var inicio = 0;

        for (
            var i = 0;
            i < informacion.valores.length;
            i++
        ) {

            var porcentaje =
                informacion.valores[i] / total * 100;

            var fin = inicio + porcentaje;

            var color = paleta[i % paleta.length];

            segmentos.push(
                color + " " + inicio + "% " + fin + "%"
            );

            inicio = fin;

            var fila = document.createElement("div");

            fila.className = "fila-leyenda";

            var punto = document.createElement("span");

            punto.className = "punto-leyenda";

            punto.style.backgroundColor = color;

            var nombre = document.createElement("span");

            nombre.textContent =
                informacion.etiquetas[i];

            var valor = document.createElement("strong");

            valor.textContent =
                formatearNumero(informacion.valores[i]) +
                " (" +
                porcentaje.toFixed(1) +
                "%)";

            fila.appendChild(punto);

            fila.appendChild(nombre);

            fila.appendChild(valor);

            leyenda.appendChild(fila);

        }

        circular.style.background =
            "conic-gradient(" +
            segmentos.join(", ") +
            ")";

        contenedor.appendChild(circular);

        contenedor.appendChild(leyenda);

    }


    // ==========================================
    // CREAR ELEMENTOS SVG
    // ==========================================

    function crearSVG(tipo, atributos) {

        var elemento = document.createElementNS(
            "http://www.w3.org/2000/svg",
            tipo
        );

        Object.keys(atributos).forEach(
            function (atributo) {

                elemento.setAttribute(
                    atributo,
                    atributos[atributo]
                );

            }
        );

        return elemento;

    }


    // ==========================================
    // GRAFICO DE EVOLUCION
    // ==========================================

    function crearLinea(id, informacion) {

        var contenedor = document.getElementById(id);

        if (!contenedor || !informacion) {

            return;

        }

        if (informacion.valores.length === 0) {

            sinDatos(contenedor);

            return;

        }

        var ancho = 600;

        var alto = 280;

        var margen = 45;

        var svg = crearSVG("svg", {
            viewBox: "0 0 600 280",
            class: "grafico-linea",
            role: "img",
            "aria-label": "Evolucion mensual de calificaciones"
        });

        var anchoUtil = ancho - margen * 2;

        var altoUtil = alto - margen * 2;

        var puntos = [];


        // LINEAS HORIZONTALES

        for (var nota = 0; nota <= 10; nota += 2) {

            var y = alto - margen -
                nota / 10 * altoUtil;

            var linea = crearSVG("line", {
                x1: margen,
                x2: ancho - margen,
                y1: y,
                y2: y,
                stroke: "#E5C9CE",
                "stroke-dasharray": "4 4"
            });

            svg.appendChild(linea);

            var textoNota = crearSVG("text", {
                x: margen - 12,
                y: y + 4,
                "text-anchor": "end",
                fill: "#695960",
                "font-size": "13"
            });

            textoNota.textContent = nota;

            svg.appendChild(textoNota);

        }


        // CALCULAR COORDENADAS

        for (
            var i = 0;
            i < informacion.valores.length;
            i++
        ) {

            var x = informacion.valores.length === 1

                ? ancho / 2

                : margen + i /
                    (informacion.valores.length - 1) *
                    anchoUtil;

            var y = alto - margen -
                informacion.valores[i] / 10 *
                altoUtil;

            puntos.push({
                x: x,
                y: y
            });

            if (
                informacion.valores.length <= 12 ||
                i % Math.ceil(
                    informacion.valores.length / 12
                ) === 0
            ) {

                var fecha = crearSVG("text", {
                    x: x,
                    y: alto - 20,
                    "text-anchor": "middle",
                    fill: "#695960",
                    "font-size": "11"
                });

                fecha.textContent =
                    informacion.etiquetas[i].slice(5);

                svg.appendChild(fecha);

            }

        }


        // DIBUJAR LINEA

        var coordenadas = puntos.map(
            function (punto) {

                return punto.x + "," + punto.y;

            }
        ).join(" ");

        var trazado = crearSVG("polyline", {
            points: coordenadas,
            fill: "none",
            stroke: "#3D5D91",
            "stroke-width": "3",
            "stroke-linejoin": "round"
        });

        svg.appendChild(trazado);


        // PUNTOS Y DATOS INTERACTIVOS

        for (var j = 0; j < puntos.length; j++) {

            var circulo = crearSVG("circle", {
                cx: puntos[j].x,
                cy: puntos[j].y,
                r: "5",
                fill: "#3D5D91",
                stroke: "#ffffff",
                "stroke-width": "2",
                class: "punto-evolucion"
            });

            var titulo = crearSVG("title", {});

            titulo.textContent =
                informacion.etiquetas[j] +
                ": " +
                formatearNumero(
                    informacion.valores[j]
                );

            circulo.appendChild(titulo);

            svg.appendChild(circulo);

        }

        contenedor.appendChild(svg);


        // VALORES DETALLADOS

        var detalle = document.createElement("details");

        detalle.className = "detalle-grafico";

        var encabezado = document.createElement("summary");

        encabezado.textContent = "Ver valores mensuales";

        detalle.appendChild(encabezado);

        for (
            var k = 0;
            k < informacion.etiquetas.length;
            k++
        ) {

            var fila = document.createElement("p");

            fila.textContent =
                informacion.etiquetas[k] +
                ": " +
                formatearNumero(
                    informacion.valores[k]
                );

            detalle.appendChild(fila);

        }

        contenedor.appendChild(detalle);

    }


    // ==========================================
    // GENERAR TODOS LOS GRAFICOS
    // ==========================================

    crearBarras(
        "graficoMaterias",
        datos.materias,
        10
    );

    crearLinea(
        "graficoEvolucion",
        datos.evolucion
    );

    crearCircular(
        "graficoAsistencias",
        datos.asistencias,
        [
            "#3D5D91",
            "#c76363",
            "#d5a34d",
            "#5A86CB"
        ]
    );

    crearCircular(
        "graficoTrabajos",
        datos.trabajos,
        [
            "#d5a34d",
            "#459c72",
            "#3D5D91"
        ]
    );

    crearBarras(
        "graficoCursos",
        datos.cursos,
        10
    );

    crearCircular(
        "graficoAprobacion",
        datos.aprobacion,
        [
            "#459c72",
            "#c76363"
        ]
    );

    crearBarras(
        "graficoEspecialidades",
        datos.especialidades
    );

    crearBarras(
        "graficoInscripciones",
        datos.inscripciones
    );

});