# Publicación de GOLPE FRANCO NEXT

- Repositorio: ivanguys-web. Las releases de versión usan exclusivamente `golpe-franco-vN`.
- El archivo oficial de cada versión se llama `GOLPE_FRANCO_NEXT.html` y debe contener el juego completo acumulativo. Nunca publicar un actualizador como si fuera el juego, ni publicar EXE.
- Publicar una release normal (no borrador ni prerelease), con notas veraces, tamaño exacto y SHA-256. Validar que el HTML funciona sin archivos externos obligatorios. Verificar el archivo descargado desde GitHub, no solo el archivo local.
- El enlace permanente exclusivo es `https://github.com/ivanalonsomendez15-cpu/ivanguys-web/releases/download/golpe-franco-latest/GOLPE_FRANCO_NEXT.html`. La etiqueta auxiliar `golpe-franco-latest` no es una versión histórica ni cambia la release latest global de IVANGUYS. El flujo sincroniza solo versiones canónicas con un HTML completo bajo el nombre acordado, comprueba los bytes y el hash y verifica el espejo descargándolo. No crear un espejo vacío.
- El portal mantiene las versiones históricas y activa enlaces de archivos reales con la etiqueta del juego. Una versión en desarrollo no equivale a una release publicada.
- Si no hay archivo completo disponible o falla el alojamiento, informar del bloqueo y conservar las releases válidas. No anunciar publicación ni proporcionar una descarga inexistente.
- La sincronización del espejo se ejecuta en el flujo de GitHub Actions tras publicaciones y en la programación de respaldo. Puede haber un intervalo de actualización; si falla, revisar el flujo antes de anunciar el enlace como actualizado.
- El portal oficial es https://ivanalonsomendez15-cpu.github.io/ivanguys-web/golpe-franco/ .
