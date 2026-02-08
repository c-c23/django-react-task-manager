# Acerca de la Aplicación

## Visión General

es una plataforma de gestión de tareas, diseñada para simplificar la organización personal y profesional. En un mundo donde la dispersión de información reduce la productividad, esta aplicación ofrece un **centro de comando centralizado** donde los usuarios pueden crear, monitorear y actualizar sus responsabilidades clave en tiempo real. Resuelve el problema del seguimiento desorganizado de tareas mediante una interfaz limpia, reactiva y una sincronización de datos.

## Características Principales

1.  **Gestión Integral de Tareas (CRUD)**:
    - **Creación Rápida**: Un formulario optimizado permite añadir nuevas tareas con validación instantánea de campos obligatorios.
    - **Visualización Clara**: Un dashboard en cuadrícula muestra todas las tareas pendientes con sus detalles clave.
    - **Edición en Contexto**: Los usuarios pueden modificar cualquier aspecto de una tarea existente sin perder el contexto.
    - **Eliminación Segura**: Confirmación de eliminación para prevenir la pérdida accidental de datos.

2.  **Experiencia de Usuario (UX) Mejorada**:
    - **Notificaciones en Tiempo Real**: Feedback visual inmediato tras cada acción exitosa (crear, actualizar, eliminar) mediante `react-hot-toast`.
    - **Validación de Formularios**: Mensajes de error claros y directos gestionados por `react-hook-form` para asegurar la integridad de los datos.
    - **Diseño Responsivo y Moderno**: Interfaz adaptativa construida con `Tailwind CSS`, optimizada para cualquier tamaño de pantalla.
    - **Navegación SPA**: Transiciones instantáneas entre vistas (Lista de Tareas <-> Formulario) sin recargas de página completa.

## Arquitectura

El proyecto sigue una arquitectura **Desacoplada Cliente-Servidor (Client-Server Decoupled Architecture)**, lo que permite el desarrollo y despliegue independiente de ambas partes:

- **Frontend (Cliente)**: Una **Single Page Application (SPA)** construida con React y Vite. La lógica de presentación está modularizada en:
  - `src/components`: Elementos reutilizables de UI (Tarjetas, Navegación, Listas).
  - `src/pages`: Vistas completas que orquestan los componentes.
  - `src/api`: Capa de servicio aislada para la comunicación HTTP, manteniendo los componentes libres de lógica de red directa.

- **Backend (Servidor)**: Una **REST API** construida con Django y Django REST Framework. Actúa como la fuente de verdad, exponiendo endpoints (`/tasks/api/v1/tasks/`) que el frontend consume mediante peticiones HTTP (GET, POST, PUT, DELETE).

Esta separación garantiza escalabilidad, mantenibilidad y la posibilidad de extender el sistema (ej: añadir una aplicación móvil nativa) sin reescribir la lógica del servidor.
