# 🥐 Panadería Pinky

## Descripción del proyecto

Proyecto académico que simula un entorno de trabajo empresarial mediante la implementación de un agente de inteligencia artificial capaz de realizar modificaciones en un sitio web a partir de solicitudes de un cliente, sin necesidad de que este tenga conocimientos de programación.

## Objetivo

Automatizar el proceso de modificación de software utilizando inteligencia artificial, control de versiones y herramientas de gestión de proyectos, manteniendo la supervisión humana antes de publicar los cambios.

##  Sitio web

[Visitar Panadería Pinky](https://extssym0del.github.io/panaderia-pinky/)

##  Tecnologías utilizadas

| Herramienta | Función |
|---|---|
| GitHub | Almacenamiento y control de versiones del código. |
| GitHub Issues | Recepción de solicitudes del cliente. |
| GitHub Actions | Ejecución automática del agente de IA. |
| Gemini API | Interpretación de solicitudes y generación de cambios. |
| Python | Implementación del agente personalizado. |
| CodeRabbit | Herramienta de revisión de código integrada al repositorio. |
| GitHub Pages | Publicación del sitio web. |
| Notion | Gestión y documentación del proyecto (pendiente de completar). |
| HTML y CSS | Estructura y diseño del sitio web. |

## 🤖 Funcionamiento del agente de IA

1. El cliente crea una solicitud mediante GitHub Issues.
2. El responsable del proyecto agrega la etiqueta `agente-ia`.
3. GitHub Actions ejecuta automáticamente el agente.
4. Gemini analiza la solicitud y los archivos del proyecto.
5. El agente modifica el código y crea un Pull Request.
6. Se solicita una revisión de código mediante CodeRabbit.
7. El responsable del proyecto verifica y aprueba los cambios.
8. GitHub Pages publica la versión actualizada del sitio.

## 📁 Estructura del proyecto

- `index.html`: página web de la panadería.
- `README.md`: documentación del proyecto.
- `.coderabbit.yaml`: configuración de CodeRabbit.
- `.github/scripts/agente.py`: agente de inteligencia artificial.
- `.github/workflows/agente-ia.yml`: automatización del agente.

##  Seguridad

La clave de acceso a Gemini se almacena mediante GitHub Actions Secrets bajo el nombre `GEMINI_API_KEY`.

El modelo de inteligencia artificial se configura mediante la variable `GEMINI_MODEL`.

Las modificaciones propuestas por el agente requieren revisión humana antes de incorporarse a la versión principal del sitio.

##  Caso de prueba

**Solicitud del cliente:** cambiar el nombre de Panadería La Espiga a Panadería Pinky, conservando el diseño y los productos existentes.

**Resultados:**

- Interpretación automática de la solicitud.
- Modificación de index.html y README.md.
- Ejecución exitosa del agente en 41 segundos.
- Generación automática del Pull Request #3.
- Creación del Pull Request #4 para intentar la revisión desde una cuenta humana.
- Revisión manual e incorporación de los cambios.
- Publicación exitosa del nuevo nombre.

##  Estado del proyecto

- [x] Creación del sitio web.
- [x] Configuración de GitHub.
- [x] Implementación del agente de IA.
- [x] Integración con Gemini.
- [x] Automatización con GitHub Actions.
- [x] Generación automática de Pull Requests.
- [x] Instalación y configuración de CodeRabbit.
- [x] Primera prueba funcional del agente.
- [x] Publicación de las modificaciones.
- [ ] Confirmación de una revisión de CodeRabbit.
- [ ] Documentación y seguimiento en Notion.

##  Infraestructura

El proyecto utiliza servicios en la nube para ejecutar las automatizaciones y la inteligencia artificial, reduciendo el consumo de recursos del equipo local.

No requiere Docker, n8n, PostgreSQL ni la instalación local de Python.

## Conclusión

El proyecto demuestra que es posible utilizar un agente de inteligencia artificial para interpretar solicitudes de clientes, modificar código automáticamente y publicar cambios bajo supervisión humana, simulando un proceso profesional de desarrollo de software.

La primera prueba fue exitosa. CodeRabbit se encuentra instalado y configurado, aunque su revisión todavía está pendiente de confirmación.
