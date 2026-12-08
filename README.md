# Panadería La Espiga

Sitio web de un cliente ficticio. Sirve para demostrar un flujo de trabajo profesional en el que el cliente pide cambios y un agente de IA los implementa.

## Flujo de trabajo

1. El cliente abre una solicitud (Issue) con la plantilla "Solicitud del cliente".
2. La solicitud se asigna al agente de IA, que prepara el cambio y abre un Pull Request. Se usa Jules, de Google, que se activa agregando la etiqueta jules al issue.
3. CodeRabbit revisa el Pull Request de forma automática.
4. Una persona del equipo revisa, aprueba y hace el merge.
5. El cambio aparece en el sitio publicado con GitHub Pages.

## Herramientas

- GitHub: código, solicitudes (Issues) y Pull Requests.
- Jules (agente de IA de Google): implementa los cambios que pide el cliente.
- CodeRabbit: revisión automática de cada Pull Request (configuración en `.coderabbit.yaml`).
- Notion: seguimiento del proyecto y de las solicitudes del cliente.
