
# AgendaTurnos - DevOps IACC Semana 8

Portal web demostrativo de información y solicitud
de horas médicas, desarrollado para la evaluación
de la Unidad 3 de DevOps.

## Descripción

AgendaTurnos es una aplicación web estática que
presenta especialidades médicas, horarios simulados,
un formulario no funcional de solicitud de hora y
una página de verificación del servicio.

No utiliza API, base de datos ni almacena datos
personales.

## Tecnologías

- HTML5
- CSS3
- Nginx Alpine
- Docker y Docker Compose
- Python unittest
- Git y GitHub
- GitHub Actions

## Requisitos

- Docker Desktop iniciado
- Docker Compose
- Git
- Python para ejecutar las pruebas locales

## Ejecución local

Desde la raíz del proyecto:

```powershell
docker compose config --quiet
docker compose up -d --build
docker compose ps
```

Abrir el portal:

http://localhost:8080/

Verificar el servicio:

http://localhost:8080/verificacion.html

La página de verificación debe mostrar el
marcador SERVICIO_OK.

## Pruebas automatizadas

Ejecutar:

```powershell
python -m unittest discover -s tests -p "test_*.py" -v
```

El proyecto incluye seis pruebas de contenido
y estructura del portal.

## Integración y despliegue continuo

El workflow se encuentra en:

.github/workflows/ci-cd.yml

Contiene tres jobs:

1. Build: valida Compose y construye la imagen.
2. Test: ejecuta pruebas y comprueba las rutas HTTP.
3. Deploy: despliega en un entorno simulado,
   verifica el servicio y publica evidencias.

Deploy se ejecuta únicamente ante un push
a la rama main, después de aprobar las pruebas.

## Monitoreo

Consultar logs:

```powershell
docker logs agendaturnos-web
```

Consultar métricas:

```powershell
docker stats --no-stream agendaturnos-web
```

## Detener el entorno

```powershell
docker compose down
```

## Seguridad

No se deben publicar credenciales, tokens,
archivos .env ni información personal.

El formulario es únicamente demostrativo y
no realiza reservas médicas reales.

## Contexto académico

Proyecto desarrollado para la Semana 8 de
DevOps IACC, Unidad 3.
