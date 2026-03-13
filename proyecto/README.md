# Foro de Mensajes

Este proyecto es un foro de mensajes público desarrollado con Flask.

## Funcionalidades
- Registro y login de usuarios
- Muro público: muestra 2-3 mensajes para visitantes, todos para usuarios autenticados
- Publicar, editar y borrar mensajes propios
- Estilos modernos con CSS

## Estructura
- `app.py`: aplicación principal Flask
- `models.py`: modelos de datos (usuarios, mensajes)
- `templates/`: vistas HTML
- `static/`: archivos CSS

## Instalación
1. Instala dependencias:
   ```bash
   pip install flask flask_sqlalchemy flask_login
   ```
2. Ejecuta la aplicación:
   ```bash
   python app.py
   ```

## Checklist de seguridad
- Validación de formularios
- Autenticación y autorización
- Reducción de información sensible
- Control de errores

## Autor
Proyecto generado por GitHub Copilot (GPT-4.1)
