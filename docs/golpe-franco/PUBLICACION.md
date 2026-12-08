# Publicación de GOLPE FRANCO NEXT

- Repositorio: ivanguys-web. Las releases de versión usan exclusivamente `golpe-franco-vN`.
- El archivo oficial de cada versión se llama `GOLPE_FRANCO_NEXT.html` y debe contener el juego completo acumulativo. Nunca publicar un actualizador como si fuera el juego, ni publicar EXE.
- Publicar una release normal (no borrador ni prerelease), con notas veraces, tamaño exacto y SHA-256. Validar que el HTML funciona sin archivos externos obligatorios. Verificar el archivo descargado desde GitHub, no solo el archivo local.
- El enlace permanente exclusivo es `https://github.com/ivanalonsomendez15-cpu/ivanguys-web/releases/download/golpe-franco-latest/GOLPE_FRANCO_NEXT.html`. La etiqueta auxiliar `golpe-franco-latest` no es una versión histórica ni cambia la release latest global de IVANGUYS. El flujo sincroniza solo versiones canónicas con un HTML completo bajo el nombre acordado, comprueba los bytes y el hash y verifica el espejo descargándolo. No crear un espejo vacío.
- El portal mantiene las versiones históricas y activa enlaces de archivos reales con la etiqueta del juego. Una versión en desarrollo no equivale a una release publicada.
- Si no hay archivo completo disponible o falla el alojamiento, informar del bloqueo y conservar las releases válidas. No anunciar publicación ni proporcionar una descarga inexistente.
- La sincronización del espejo se ejecuta en el flujo de GitHub Actions tras publicaciones y en la programación de respaldo. Puede haber un intervalo de actualización; si falla, revisar el flujo antes de anunciar el enlace como actualizado.
- El portal oficial es https://ivanalonsomendez15-cpu.github.io/ivanguys-web/golpe-franco/ .


## Protocolo editorial permanente de IVANGUYS Studio (8 de diciembre de 2026)

Ámbito: GOLPE FRANCO NEXT, identificador `golpe-franco`. Se aplica a cada nueva versión de este videojuego, junto con las reglas de publicación anteriores. Portal: https://ivanalonsomendez15-cpu.github.io/ivanguys-web/studio/ .

### Noticia de lanzamiento

- Publicar primero el juego HTML completo y acumulativo, conservar todas las versiones y mantener el enlace permanente. No sustituirlo por un parche, actualizador o ejecutable.
- Añadir una noticia original de estilo periodístico profesional a `studio/news/golpe-franco.json` sin eliminar las anteriores. Leer el archivo vigente antes de modificarlo.
- Campos: `version`, `date` (AAAA-MM-DD, fecha real), `published` (booleano), `title`, `summary` (subtítulo y entradilla breve), `cover`, `coverAlt`, `sections` (objetos con `heading`, `paragraphs` y opcionalmente `bullets`), `images` (objetos con `src`, `alt`, `caption`).
- Incluir titular, subtítulo, introducción, análisis gráfico, jugabilidad, funcionalidades, errores corregidos, comparación con la versión anterior, rendimiento medido, galería con pies de foto, estado real, conclusión y enlace permanente. Si una medición no existe, indicarlo; no inventar resultados, capturas ni mejoras.
- Priorizar capturas auténticas; producir arte promocional específico en grandes actualizaciones cuando sea posible. Identificar claramente todo arte conceptual como tal. Cada imagen nueva debe tener al menos 1600 píxeles de anchura, estar optimizada para web, contar con texto alternativo y alojarse en `studio/assets/` o en los adjuntos de la release. En JSON, usar rutas relativas `assets/nombre.webp` o URLs directas verificadas.
- `published: true` solo después de comprobar la release real del HTML completo y el enlace permanente. No anunciar un lanzamiento si la transferencia o las verificaciones están pendientes.

### Manual público

- Crear o actualizar exclusivamente `studio/guides/golpe-franco.json` con `version` y `sections`; cada sección incluye `heading`, `paragraphs` y, cuando corresponda, `controls` con pares de acción y explicación.
- Documentar exhaustivamente las funciones públicas verificadas de esa versión: teclado, ratón, mando, controles táctiles, modos, multijugador, ajustes, menús, mecánicas, progresión, personalización, estrategias, solución de incidencias, preguntas frecuentes y novedades. No inventar controles ni funciones.
- Excluir códigos privados de creador o creador de contenido, credenciales, contraseñas, secretos, accesos internos y funciones reservadas al desarrollador. Revisar también imágenes y metadatos para evitar divulgaciones.

### Cierre de cada lanzamiento

1. Confirmar que el HTML completo está publicado bajo la etiqueta histórica correspondiente y en el enlace permanente exclusivo; comprobar descarga, bytes, SHA-256 y funcionamiento real.
2. Verificar el JSON de noticias, la conservación de entradas anteriores, la accesibilidad y resolución de las imágenes y la versión del manual; comprobar que IVANGUYS Studio muestra correctamente los datos.
3. No modificar noticias, guías, releases ni archivos de otros videojuegos como parte de una publicación de GOLPE FRANCO NEXT.
4. Comprobar el despliegue de GitHub Pages cuando sea accesible. Informar de pruebas realizadas, fallos y verificaciones pendientes sin declarar éxito antes de tiempo.
5. Entregar también el HTML completo descargable en la conversación; no presentar un actualizador como entrega completa.

Si no hay una nueva versión realmente publicada, conservar las noticias y guías vigentes, sin generar una noticia de lanzamiento ficticia ni presentar como manual validado una guía de una versión inaccesible.
