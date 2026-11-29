# CloudFlow DevOps

Proyecto desarrollado para la asignatura **Ingeniería DevOps** como parte de la Evaluación Parcial N°1.

## Descripción

CloudFlow DevOps es un proyecto orientado a implementar un flujo de trabajo DevOps utilizando herramientas de control de versiones, colaboración, automatización y servicios Cloud.

El proyecto utiliza Git y GitHub para administrar el código fuente y su trazabilidad, GitHub Actions para automatizar procesos de integración y despliegue, y AWS EC2 como entorno Cloud para alojar el sitio web mediante Apache HTTP Server.

El flujo implementado permite validar los cambios realizados en el repositorio y desplegar automáticamente el sitio web hacia una instancia EC2.

## Tecnologías utilizadas

- Git
- GitHub
- GitHub Actions
- AWS EC2
- Amazon Linux 2023
- Apache HTTP Server
- HTML
- CSS
- SSH

## Estrategia de ramificación

Para el desarrollo del proyecto se utilizó una estrategia basada en **GitFlow**.

La estructura utilizada considera las siguientes ramas:

- `main`: contiene la versión estable del proyecto.
- `develop`: contiene los cambios que se encuentran en desarrollo e integración.
- `feature/<nombre>`: utilizada para desarrollar nuevas funcionalidades sin modificar directamente las ramas principales.
- `hotfix/<nombre>`: utilizada para realizar correcciones sobre la versión estable del proyecto.

Durante el desarrollo se utilizaron las siguientes ramas:

- `feature/diseno-inicial`
- `feature/seccion-servicios`
- `hotfix/correccion-titulo`

## Justificación de la estrategia de ramificación

Elegimos GitFlow porque era una metodología que ya conocíamos y personalmente nos resultaba más fácil de comprender y utilizar durante el desarrollo del proyecto.

La separación entre `main` y `develop` nos permitió mantener un trabajo más ordenado y una estructura más limpia. `main` se utilizó para mantener una versión estable del proyecto, mientras que `develop` permitió integrar y comprobar los cambios antes de incorporarlos definitivamente a la rama principal.

Las ramas `feature` fueron útiles para desarrollar nuevas funcionalidades de manera separada. De esta forma pudimos trabajar en cambios específicos sin afectar directamente la versión estable ni otros avances del proyecto. Posteriormente, estas funcionalidades fueron integradas mediante Pull Requests, permitiendo mantener una mejor trazabilidad de los cambios.

La rama `hotfix` permitió realizar una corrección específica sobre la versión estable. Esto ayudó a comprender cómo se pueden solucionar problemas de manera controlada y posteriormente sincronizar esa corrección con la rama de desarrollo.

Además, el uso de Pull Requests permitió revisar los cambios antes de integrarlos, identificar claramente qué modificaciones pertenecían a cada rama y mantener un registro del avance realizado.

En comparación con **trunk-based development**, consideramos que GitFlow fue más adecuado para este proyecto porque su separación mediante ramas `main`, `develop`, `feature` y `hotfix` nos permitió visualizar de manera más clara las diferentes etapas del desarrollo.

Trunk-based development se basa en integraciones frecuentes alrededor de una rama principal y en el uso de ramas de corta duración. Para nuestro proyecto preferimos GitFlow porque su estructura resultó más fácil de manejar y entender, especialmente al momento de separar nuevas funcionalidades, correcciones y versiones estables.

## Flujo de trabajo

El flujo utilizado durante el proyecto fue el siguiente:

1. Se creó la rama `main` con la estructura inicial del proyecto.
2. A partir de `main` se creó la rama `develop`.
3. Las nuevas funcionalidades se desarrollaron mediante ramas `feature`.
4. Cada `feature` fue integrada a `develop` mediante Pull Request.
5. La corrección realizada mediante `hotfix` se originó desde `main`.
6. El `hotfix` fue integrado a `main` mediante Pull Request.
7. Posteriormente, la corrección de `main` fue sincronizada con `develop`.
8. La versión desarrollada en `develop` fue integrada finalmente a `main`.
9. GitHub Actions se utilizó para validar automáticamente el proyecto y desplegar el sitio web hacia AWS EC2.

El flujo general puede representarse de la siguiente manera:

```text
feature/diseno-inicial ───────┐
                              │
feature/seccion-servicios ────┼──► develop
                              │
                              ▼
                        GitHub Actions
                              │
                              ▼
                           AWS EC2
                              │
                              ▼
                         Apache HTTP
                              │
                              ▼
                           Sitio Web


main ──► hotfix/correccion-titulo ──► main
                                      │
                                      ▼
                                   develop
```

## Convención de nombres de ramas

Para mantener una estructura clara dentro del repositorio se establecieron las siguientes convenciones:

```text
feature/<nombre-descriptivo>
hotfix/<nombre-descriptivo>
```

Ejemplos utilizados:

```text
feature/diseno-inicial
feature/seccion-servicios
hotfix/correccion-titulo
```

Los nombres de las ramas deben:

- Estar escritos en minúsculas.
- Utilizar nombres descriptivos.
- Separar palabras mediante guiones.
- Identificar claramente el propósito de la rama.

## Convención de commits

Para los mensajes de commit se utilizó una convención basada en **Conventional Commits**.

Los principales tipos utilizados fueron:

- `feat`: incorporación de una nueva funcionalidad.
- `fix`: corrección de un problema.
- `docs`: cambios relacionados con documentación.
- `chore`: tareas de mantenimiento o configuración.
- `ci`: cambios relacionados con integración o despliegue continuo.

Ejemplos utilizados durante el proyecto:

```text
chore: crear estructura inicial del proyecto

feat: implementar diseño inicial del sitio web

feat: agregar seccion de tecnologias utilizadas

fix: corregir titulo de la pagina

docs: documentar estrategia y buenas practicas del repositorio

ci: agregar pipeline de validacion y despliegue
```

Esta convención permite identificar rápidamente el propósito de cada cambio realizado en el repositorio.

## Pull Requests

Los cambios importantes se integraron mediante Pull Requests.

Durante el proyecto se realizaron Pull Requests para:

- Integrar `feature/diseno-inicial` a `develop`.
- Integrar `feature/seccion-servicios` a `develop`.
- Integrar `hotfix/correccion-titulo` a `main`.
- Integrar la versión desarrollada desde `develop` hacia `main`.

Antes de realizar un merge se debe comprobar:

- Que la rama de origen sea correcta.
- Que la rama de destino corresponda al flujo definido.
- Que los archivos modificados sean los esperados.
- Que el título del Pull Request describa claramente el cambio.
- Que la descripción detalle las modificaciones realizadas.
- Que no existan conflictos de merge.
- Que las validaciones automáticas hayan finalizado correctamente.

## Estrategia de revisión

Antes de aprobar un cambio se revisan los siguientes aspectos:

1. Funcionamiento correcto del cambio.
2. Archivos modificados.
3. Calidad y organización del código.
4. Uso correcto de las ramas.
5. Convención utilizada en los commits.
6. Posibles conflictos con otros cambios.
7. Ausencia de credenciales o información sensible.
8. Resultado de las validaciones realizadas por GitHub Actions.

Esta revisión permite reducir errores antes de incorporar cambios a las ramas principales.

## Estructura del repositorio

La estructura principal del proyecto es:

```text
cloudflow-devops/
│
├── .github/
│   └── workflows/
│       └── ci-cd.yml
│
├── index.html
│
└── README.md
```

### `.github/workflows/`

Contiene el workflow utilizado por GitHub Actions.

### `index.html`

Contiene el sitio web que es publicado automáticamente en AWS EC2.

### `README.md`

Contiene la documentación técnica, estrategia de trabajo, convenciones y buenas prácticas utilizadas durante el proyecto.

## Integración y despliegue continuo

El proyecto utiliza **GitHub Actions** para implementar un flujo básico de CI/CD.

El workflow se encuentra en:

```text
.github/workflows/ci-cd.yml
```

El workflow se activa en los siguientes eventos:

```text
push → develop

pull_request → main
```

### Integración Continua — CI

Cuando se ejecuta el workflow se realizan validaciones automáticas sobre el repositorio.

Entre ellas:

- Descarga del código fuente.
- Verificación de la existencia de `index.html`.
- Verificación de la existencia de `README.md`.
- Validación básica de la estructura HTML.

Esto permite detectar problemas antes de continuar con el proceso de despliegue.

### Despliegue Continuo — CD

Cuando ocurre un `push` hacia la rama `develop` y las validaciones finalizan correctamente, GitHub Actions ejecuta el proceso de despliegue.

El proceso realiza:

```text
GitHub
   │
   ▼
GitHub Actions
   │
   ├── Validación
   │
   ▼
Conexión SSH
   │
   ▼
AWS EC2
   │
   ▼
/var/www/html/
   │
   ▼
Apache HTTP Server
```

El archivo `index.html` se copia automáticamente hacia la instancia EC2 y posteriormente se publica mediante Apache.

## Entorno Cloud

Para alojar el sitio web se utilizó una instancia **AWS EC2**.

La instancia utiliza:

```text
Sistema operativo: Amazon Linux 2023
Servidor web: Apache HTTP Server
Protocolo web: HTTP
Puerto web: TCP 80
Administración: SSH
Puerto SSH: TCP 22
```

Apache publica el sitio desde:

```text
/var/www/html/
```

El servicio utilizado corresponde a:

```text
httpd
```

## Seguridad

Las credenciales utilizadas por GitHub Actions no se encuentran almacenadas directamente dentro del repositorio.

Para proteger los datos de conexión se utilizaron **GitHub Secrets**.

Los secrets configurados son:

```text
EC2_HOST
EC2_USER
EC2_SSH_KEY
```

### `EC2_HOST`

Contiene la dirección del servidor EC2.

### `EC2_USER`

Contiene el usuario utilizado para realizar la conexión mediante SSH.

### `EC2_SSH_KEY`

Contiene la clave privada utilizada por GitHub Actions para autenticarse en la instancia EC2.

La clave privada no debe almacenarse directamente dentro del repositorio.

## Buenas prácticas

Durante el proyecto se aplicaron buenas prácticas de control de versiones y trabajo colaborativo, entre ellas:

- No trabajar directamente sobre `main` para desarrollar nuevas funcionalidades.
- Utilizar ramas específicas según el tipo de cambio.
- Utilizar nombres de ramas descriptivos.
- Mantener mensajes de commit claros.
- Utilizar Pull Requests antes de integrar cambios.
- Revisar los cambios antes de realizar un merge.
- Mantener documentación actualizada.
- Evitar almacenar credenciales dentro del repositorio.
- Utilizar GitHub Secrets para información sensible.
- Validar automáticamente el proyecto mediante GitHub Actions.
- Mantener trazabilidad mediante commits y Pull Requests.

## Resultado

El proyecto permitió implementar un flujo DevOps en el que los cambios realizados localmente pueden ser enviados a GitHub, validados automáticamente mediante GitHub Actions y posteriormente desplegados hacia una instancia AWS EC2.

El flujo implementado es:

```text
Desarrollo local
      │
      ▼
     Git
      │
      ▼
    GitHub
      │
      ▼
Pull Requests
      │
      ▼
GitHub Actions
      │
      ├── CI: Validación
      │
      └── CD: Despliegue
                │
                ▼
             AWS EC2
                │
                ▼
              Apache
                │
                ▼
             Sitio Web
```

## Uso de Inteligencia Artificial

Durante el desarrollo del proyecto se utilizó ChatGPT como herramienta de apoyo para orientar pasos de configuración, revisar sintaxis y mejorar la organización y redacción de la documentación.

Las configuraciones implementadas fueron comprobadas mediante su ejecución en Git, GitHub, GitHub Actions y AWS EC2.

## Autores

Proyecto desarrollado como parte de la **Evaluación Parcial N°1 de Ingeniería DevOps**.





---

# Evaluación Parcial N°3 — Observabilidad y entornos reales en DevOps

**Asignatura:** Ingeniería DevOps  
**Sigla:** DOY0101  
**Proyecto:** CloudFlow DevOps  
**Versión:** 3.0.0  
**Fecha:** 28 de noviembre de 2026  

## 1. Introducción

La tercera etapa del proyecto CloudFlow DevOps contempla la extensión de la infraestructura y del microservicio desarrollado durante las evaluaciones anteriores, incorporando herramientas de observabilidad, pruebas automatizadas, contenerización y orquestación en la nube.

El proyecto incorpora un microservicio desarrollado con Flask, desplegado mediante Kubernetes K3s sobre una instancia AWS EC2, junto con herramientas especializadas para la recopilación de métricas, centralización de registros y visualización de información operacional.

## 2. Objetivos

- Implementar un microservicio contenerizado mediante Docker.
- Desplegar la aplicación en un entorno Kubernetes alojado en AWS.
- Incorporar mecanismos de monitoreo mediante Prometheus.
- Centralizar los registros mediante Grafana Alloy y Loki.
- Implementar visualizaciones mediante Grafana.
- Incorporar pruebas automatizadas y mecanismos de seguridad.
- Mantener la trazabilidad del código fuente mediante Git y GitHub.

## 3. Tecnologías utilizadas

| Tecnología | Función |
|---|---|
| Git | Control de versiones. |
| GitHub | Repositorio remoto y trazabilidad. |
| GitHub Actions | Pipeline CI/CD desarrollado anteriormente. |
| Python | Lenguaje de programación. |
| Flask | Desarrollo del microservicio. |
| Gunicorn | Servidor WSGI. |
| Pytest | Pruebas automatizadas. |
| Pytest-cov | Medición de cobertura. |
| Docker | Construcción de imágenes y contenedores. |
| AWS EC2 | Infraestructura en la nube. |
| Amazon Linux 2023 | Sistema operativo del servidor. |
| Kubernetes K3s | Orquestación de contenedores. |
| Prometheus | Recolección de métricas. |
| Grafana Alloy | Recolección de registros. |
| Loki | Centralización y consulta de registros. |
| Grafana | Visualización de métricas. |
| SSH y SCP | Administración y transferencia segura. |

## 4. Arquitectura implementada

La infraestructura se encuentra alojada en una instancia AWS EC2 con Amazon Linux 2023, dos CPU virtuales, 8 GiB nominales de memoria RAM y un volumen de almacenamiento ampliado a 30 GiB.

Se instaló Kubernetes mediante K3s y se configuraron dos namespaces:

- cloudflow: contiene el microservicio y sus dos réplicas.
- monitoring: contiene Prometheus, Loki, Grafana Alloy y Grafana.

Los componentes se comunican mediante servicios internos de tipo ClusterIP. El acceso administrativo desde Windows se realiza utilizando conexiones SSH y mecanismos de port forwarding.

## 5. Desarrollo del microservicio

Se implementó una aplicación Flask denominada CloudFlow DevOps, versión 3.0.0, que incorpora los siguientes endpoints:

| Endpoint | Función |
|---|---|
| / | Página principal del proyecto. |
| /health | Comprobación de disponibilidad. |
| /api/status | Consulta del estado del microservicio. |
| /metrics | Exposición de métricas para Prometheus. |
| /api/error | Generación controlada de errores, deshabilitada por defecto. |

La aplicación registra información relacionada con el método HTTP, endpoint, código de respuesta y duración del procesamiento.

## 6. Pruebas automatizadas y cobertura

Se implementaron siete pruebas automatizadas utilizando Pytest:

- test_home
- test_health
- test_api_status
- test_metrics
- test_not_found
- test_error_disabled
- test_controlled_error

Las pruebas fueron ejecutadas mediante los comandos:

```bash
python -m pytest -v
```

```bash
python -m pytest --cov=app --cov-report=term-missing --cov-report=xml --cov-fail-under=80
```

Resultados obtenidos:

| Indicador | Resultado |
|---|---:|
| Pruebas ejecutadas | 7 |
| Pruebas aprobadas | 7 |
| Pruebas fallidas | 0 |
| Cobertura mínima configurada | 80 % |
| Cobertura obtenida | 97,73 % |
| Sentencias evaluadas | 44 |
| Sentencias sin cobertura | 1 |

Se generó adicionalmente el archivo coverage.xml como reporte de cobertura.

La validación se ejecutó localmente. Su incorporación al pipeline actualizado quedó pendiente.

## 7. Contenerización mediante Docker

Se creó un Dockerfile basado en Python Slim, incorporando las dependencias necesarias y utilizando Gunicorn como servidor de aplicaciones.

La imagen construida fue:

```text
cloudflow-devops:3.0.0
```

Se configuraron mecanismos de comprobación de disponibilidad mediante HEALTHCHECK, ejecución con un usuario sin privilegios root y desactivación de la generación controlada de errores por defecto.

La ejecución del contenedor fue verificada mediante docker ps, docker logs y solicitudes HTTP a los endpoints del microservicio.

## 8. Despliegue en Kubernetes — IE2

Se implementó Kubernetes K3s dentro de una instancia AWS EC2.

La imagen Docker fue exportada, transferida mediante SCP e importada al motor Containerd del clúster.

Mediante manifiestos YAML se crearon los recursos necesarios para desplegar el microservicio.

Resultados verificados:

| Recurso | Resultado |
|---|---|
| Namespace | cloudflow |
| Deployment | cloudflow-app |
| Réplicas solicitadas | 2 |
| Réplicas disponibles | 2 |
| Servicio | cloudflow-service |
| Tipo de servicio | ClusterIP |
| Puerto | 5000/TCP |

Se verificó el funcionamiento de ambas réplicas, los endpoints del servicio y el consumo de recursos mediante Metrics Server.

El despliegue fue realizado manualmente mediante kubectl. La automatización completa desde GitHub Actions quedó pendiente.

## 9. Implementación de Prometheus — IE1

Se desplegó Prometheus dentro del namespace monitoring.

Se configuraron permisos RBAC, descubrimiento automático de pods, almacenamiento persistente y recolección de métricas cada 15 segundos.

Se asignó un volumen persistente de 5 GiB y una retención configurada de siete días, sujeta al límite de almacenamiento establecido.

La sección Targets confirmó tres objetivos activos:

- Primera réplica de CloudFlow.
- Segunda réplica de CloudFlow.
- Servidor Prometheus.

Se realizaron consultas PromQL relacionadas con disponibilidad, solicitudes HTTP, códigos de respuesta, memoria, CPU y tiempos de procesamiento.

### 9.1. Resultados de la línea base

| Indicador | Resultado |
|---|---:|
| Targets activos | 3/3 |
| Réplicas monitoreadas | 2/2 |
| Solicitudes HTTP acumuladas | 452 |
| Respuestas HTTP 200 | 451 |
| Respuestas HTTP 404 | 1 |
| Respuestas HTTP 5xx observadas | 0 |
| CPU de los procesos | 0,1143 % de un núcleo |
| Memoria residente | 85,49 MiB |
| Tiempo promedio de procesamiento | 0,111 ms |

Los resultados corresponden al momento histórico de evaluación seleccionado en Prometheus. Las solicitudes incluyen comprobaciones automáticas de disponibilidad realizadas por Kubernetes.

## 10. Logging centralizado mediante Loki y Grafana Alloy — IE1

Se desplegó Loki como sistema de almacenamiento y consulta de registros, asignándole un volumen persistente de 5 GiB.

Grafana Alloy fue configurado para descubrir automáticamente las réplicas del microservicio y recolectar sus registros mediante la API de Kubernetes.

Se utilizaron permisos RBAC restringidos al namespace cloudflow.

Se verificó la recepción de registros provenientes de ambas réplicas mediante consultas a la API de Loki.

### 10.1. Validación de solicitudes exitosas

Se generaron diez solicitudes al endpoint /api/status y posteriormente se ejecutó una consulta LogQL limitada a cinco registros.

```logql
{namespace="cloudflow",app="cloudflow-app"} |= "endpoint=/api/status" |= "status=200"
```

La consulta recuperó cinco registros HTTP 200 provenientes de ambas réplicas.

### 10.2. Detección de errores

Se generó una solicitud hacia una ruta inexistente, obteniendo una respuesta HTTP 404.

El registro fue recuperado mediante la consulta:

```logql
{namespace="cloudflow",app="cloudflow-app"} |= "status=404"
```

Registro obtenido:

```text
2026-11-29 01:43:48,001 INFO method=GET endpoint=unknown status=404 duration=0.0004s
```

Se comprobó la capacidad de identificar el pod responsable, el código de respuesta y la duración del procesamiento.

## 11. Implementación de Grafana — IE3

Se desplegó Grafana dentro de Kubernetes con almacenamiento persistente de 2 GiB y credenciales administradas mediante un Secret.

Se configuraron las fuentes de datos:

- Prometheus: métricas.
- Loki: registros centralizados.

Se verificó la conectividad interna con Prometheus mediante consultas ejecutadas directamente desde el contenedor de Grafana.

También se comprobó la conexión con Loki mediante los registros de la aplicación.

Se inició la construcción del dashboard CloudFlow DevOps - Observabilidad, implementando un panel Stat para visualizar las réplicas disponibles.

Consulta utilizada:

```promql
sum(up{job="cloudflow"}) or vector(0)
```

El resultado obtenido fue de dos réplicas disponibles.

La construcción de los paneles restantes y la integración de las métricas del pipeline quedaron pendientes.

## 12. Seguridad y cumplimiento — IE5

Durante el desarrollo se incorporaron las siguientes medidas:

- Acceso administrativo mediante SSH.
- Transferencia de archivos mediante SCP.
- Restricción del acceso SSH mediante grupos de seguridad de AWS.
- Ejecución del microservicio mediante un usuario sin privilegios root.
- Administración de la contraseña de Grafana mediante Kubernetes Secrets.
- Desactivación del acceso anónimo a Grafana.
- Servicios internos mediante ClusterIP.
- Permisos RBAC restringidos para la recolección de métricas y registros.
- Exclusión del entorno virtual, archivos temporales y determinadas credenciales mediante .gitignore y .dockerignore.
- Configuración de un umbral mínimo de cobertura del 80 % para las pruebas locales.

La implementación de auditorías automatizadas de seguridad, análisis de vulnerabilidades y políticas adicionales de protección de ramas quedó pendiente de completar.

## 13. Integración con CI/CD y trazabilidad — IE4

El proyecto mantiene el repositorio y el pipeline GitHub Actions desarrollado en las evaluaciones anteriores.

Para la tercera evaluación se creó la rama:

```text
feature/ep3-observabilidad
```

Se registró el commit:

```text
2285f6e
feat: implementar microservicio Flask con metricas, pruebas y Docker
```

El código del microservicio, las dependencias, las pruebas automatizadas y el Dockerfile fueron publicados en el repositorio remoto.

El pipeline existente contempla validación del sitio web y despliegue del proyecto anterior sobre AWS EC2.

La arquitectura propuesta para su extensión contempla las siguientes etapas:

1. Recuperación del código fuente.
2. Instalación de dependencias.
3. Ejecución de pruebas automatizadas.
4. Validación de cobertura mínima.
5. Construcción de la imagen Docker.
6. Auditoría de seguridad.
7. Despliegue automatizado en Kubernetes.
8. Verificación de disponibilidad y observabilidad.

Estas etapas describen la integración prevista. La ejecución automatizada completa del nuevo microservicio no fue implementada ni verificada durante esta entrega.

## 14. Pruebas controladas y recuperación de infraestructura — IE6

Se ejecutaron pruebas locales correspondientes a errores controlados del microservicio y se comprobó la detección de respuestas HTTP 404 mediante Loki.

Durante el desarrollo, la sesión AWS Learner Lab se interrumpió, provocando la pérdida de conectividad SSH.

Después de recuperar la instancia EC2 y actualizar su dirección IP pública, se comprobó:

- Recuperación del clúster Kubernetes.
- Funcionamiento de las dos réplicas.
- Recuperación de Prometheus, Loki y Grafana Alloy.
- Conservación de los manifiestos de configuración.
- Conservación de los volúmenes persistentes asignados.
- Descubrimiento automático de las nuevas direcciones IP de los pods.
- Recuperación de tres objetivos activos en Prometheus.

Se configuró un umbral de cobertura mínima en Pytest, pero no se ejecutó una prueba de falla crítica dentro del pipeline GitHub Actions actualizado.

Por lo tanto, la detención automatizada del pipeline ante una falla crítica permanece pendiente de demostración.

## 15. Estado de cumplimiento de los indicadores

| Indicador | Actividad | Estado |
|---|---|---|
| IE1 | Monitoreo, métricas y logging | Implementado y verificado. |
| IE2 | Despliegue orquestado en la nube | Implementado manualmente; automatización pendiente. |
| IE3 | Dashboard de observabilidad | Implementación parcial. |
| IE4 | Documentación e integración CI/CD | Documentación disponible; integración parcial. |
| IE5 | Seguridad y cumplimiento automatizado | Implementación parcial. |
| IE6 | Detención del pipeline ante fallas críticas | Pendiente de demostración. |

## 16. Limitaciones del proyecto

La infraestructura utiliza un clúster Kubernetes de un solo nodo. Aunque el microservicio dispone de dos réplicas, ambas dependen de la misma instancia EC2.

El dashboard de Grafana se encuentra parcialmente desarrollado y la actualización completa del pipeline CI/CD permanece pendiente.

Los servicios de monitoreo utilizan almacenamiento local persistente y no constituyen una arquitectura distribuida de alta disponibilidad.

## 17. Declaración de uso de inteligencia artificial

Se utilizó ChatGPT como herramienta de apoyo durante la preparación de instrucciones, revisión de comandos, diagnóstico de incidencias, organización de evidencias y redacción descriptiva de la documentación.

Los procedimientos fueron ejecutados en los entornos de laboratorio y sus resultados fueron registrados mediante capturas de pantalla y salidas de consola.

## 18. Conclusiones y reflexión individual

[Completar personalmente esta sección, incluyendo el aprendizaje obtenido, la contribución individual, las decisiones técnicas, las dificultades enfrentadas y las oportunidades de mejora.]

## 19. Referencias técnicas

- https://docs.aws.amazon.com/ec2/
- https://docs.k3s.io/
- https://kubernetes.io/docs/
- https://docs.docker.com/
- https://prometheus.io/docs/
- https://grafana.com/docs/loki/
- https://grafana.com/docs/alloy/
- https://grafana.com/docs/grafana/
- https://docs.pytest.org/
- https://docs.github