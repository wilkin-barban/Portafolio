# Changelog

Todos los cambios relevantes de este proyecto se documentan en este archivo.

El formato sigue [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y el proyecto usa versionado semántico.

## [1.1.8] - 2026-11-30

### Cambiado

- Referencia de **Trindade Massas** sincronizada a **`v0.8.13`** en los diccionarios ES/EN/PT (`public/locales/{es,en,pt}.json`).
- Portada OpenGraph `public/assets/og-cover.png` regenerada a 1280×640 con la referencia vigente `v0.8.13`.

### Agregado

- `public/assets/og-cover.source.html` y `scripts/render-og-cover.mjs`: la portada tiene fuente versionada y se vuelve a renderizar con un comando. Antes sólo existía el PNG, así que cada actualización obligaba a rehacerlo a mano.
- Test dedicado en `tests/data.test.js` ajustado a `v0.8.13` en ES/EN/PT.

### Verificación

- `npm run check` y `npm test` en verde.
- Endpoints públicos `/api/stats` y `/api/gallery/Trindade` verificados tras el despliegue en el VPS.

## [1.1.7] - 2026-11-27

### Cambiado

- Referencia de **Trindade Massas** sincronizada a **`v0.8.12`** en los diccionarios ES/EN/PT (`public/locales/{es,en,pt}.json`).
- Imagen OpenGraph `public/assets/og-cover.png` regenerada a 1280×640 con los 7 proyectos actuales (incluyendo Cauce) y la referencia vigente `Trindade Massas v0.8.12`.
- `assetVersion` actualizado a `20261127-1` en `public/js/modules/projects.js` y metadatos OpenGraph/Twitter/script en `public/index.html`.
- Versión del paquete incrementada a `1.1.7` (`package.json` y `package-lock.json`) y documentación actualizada en `README.md` y `docs/releases/v1.1.7.md`.

### Agregado

- Test dedicado en `tests/data.test.js` verificando metadatos, capturas reales y consistencia de `Trindade Massas v0.8.12` en ES/EN/PT.

### Verificación

- `npm run check` y `npm test` pasando con **29/29** pruebas.

## [1.1.6] - 2026-11-22

### Agregado

- **Cauce** como séptimo proyecto del portafolio: conversor multimedia nativo para Ubuntu 26.04 con daemon en Rust, GUI GTK4/Libadwaita, SQLite WAL y 13 presets con FFmpeg.
- Tres capturas reales en `public/Cauce/`: vista de conversión, cola persistente y catálogo de presets.
- Caso de estudio en español, inglés y portugués (ES/EN/PT).

### Cambiado

- Contador de proyectos en `index.html` incrementado de 6 a 7.
- `assetVersion` actualizado a `20261122-1` en `projects.js` y metadatos de OpenGraph.
- Versión del paquete a 1.1.6.

### Verificación

- `npm run check` y `npm test` pasando con 28/28 pruebas.
- Validado con `verify-portfolio.sh`.

## [1.1.5] - 2026-11-14

### Agregado

- **Segmenta** como sexto proyecto: gestor de descargas nativo para Ubuntu 26.04 con HTTP
  segmentado, torrents, YouTube y HLS/DASH; daemon Rust, CLI, GUI GTK4/Libadwaita y extensión de
  navegador.
- Tres capturas reales en `public/Segmenta/`: lista principal, progreso de descarga y preferencias.
- Caso de estudio ES/EN/PT con problema, solución, resultado, métodos de instalación, pasos y
  comando de compilación.
- **Rust** y **GTK4 / Libadwaita** en el stack del portafolio y en las habilidades compartidas.

### Cambiado

- Contador de proyectos de 5 a 6 y metadatos de `projects.json` alineados con el perfil de GitHub.
- `assetVersion` actualizado a `20261114-1` para invalidar caché de datos, locales y galerías.
- README y estructura actualizados a `docs/releases/v1.1.5.md`.

### Verificación

- `npm run check` y `npm test` (26/26 tests OK).
- Las tres capturas de Segmenta existen y la API de galería autoriza la carpeta.
- CI y build Docker en verde.

## [1.1.4] - 2026-11-08

### Cambiado

- Email de contacto del portafolio actualizado a **wilkin.barban@gmail.com**.
- README, `public/data/config.json` y test de configuración actualizados.
- `assetVersion` actualizado a `20261109-4`.

### Verificación

- `npm run check` y `npm test`: 24/24 tests OK.
- CI y build Docker en verde.
- Contacto y email live verificados.

## [1.1.3] - 2026-11-08

### Cambiado

- El proyecto **Portafolio** ya no se muestra dentro de su propia sección de proyectos; quedan cinco proyectos de producto.
- Eliminadas la entrada de Portafolio, sus textos ES/EN/PT y la carpeta de capturas `public/Portafolio/`.
- Contador y `/api/stats` actualizados a 5 proyectos.
- `assetVersion` `20261109-3` y `Cache-Control: no-cache` para HTML/JSON.
- README y README del perfil sin la fila de Portafolio.

### Verificación

- `npm run check` y `npm test`: 24/24 tests OK.
- CI y build Docker en verde.
- Galerías de los cinco proyectos verificadas en live.

## [1.1.2] - 2026-11-08

### Cambiado

- FF-Converter: añadidas **Catálogo de Perfiles** y **Diagnóstico del sistema**; la galería queda con tres capturas de interfaz.
- `assetVersion` actualizado a `20261109-2` para invalidar la caché de la galería.

### Verificación

- `npm run check` y `npm test`: 24/24 tests OK.
- CI y build Docker en verde.
- Galería live de FF-Converter con tres imágenes y hashes coincidentes.

## [1.1.1] - 2026-11-08

### Cambiado

- CRM Sofia Manager: reemplazadas las dos capturas de login de operador/móvil por **Métricas & Desempeño** y **Estoque & Combos**.
- Trindade Massas: reemplazadas las dos capturas de login por **Dashboard**, **Lançamento de Massas** y **Calculador de Estoque** (tres imágenes).
- Super Chat Manager: añadidas **AI Management Panel** y **Theme Catalog / Appearance**; la demo del widget queda como tercera captura.
- `assetVersion` actualizado a `20261109-1` para invalidar la caché de las galerías.

### Verificación

- `npm run check` y `npm test`: 24/24 tests OK.
- CI y build Docker en verde.
- Galerías live verificadas para los seis proyectos.

## [1.1.0] - 2026-11-08

### Agregado

- Portafolio actualizado con los seis proyectos publicados actualmente: CRM Sofia Manager, Trindade Massas, Super Chat Manager, FF-Converter, pi-auto-compaction y Portafolio.
- Casos de estudio ES/EN/PT con problema, solución, resultado, métodos de instalación, pasos y comandos reales.
- Enlaces de “Ver en vivo” para CRM, Trindade y Portafolio, además de repositorio y última release en cada proyecto.
- Biblioteca de capturas reconstruida con imágenes reales de las aplicaciones: CRM (cliente, operador y móvil), Trindade (web y móvil), Super Chat Manager, FF-Converter, pi-auto-compaction y el propio Portafolio.
- Imagen OG/social preview `public/assets/og-cover.png` de 1280×640 generada desde el sitio actualizado.
- `CHANGELOG.md`, notas de release en `docs/releases/v1.1.0.md`, `SECURITY.md` y `LICENSE`.

### Cambiado

- Migración al repositorio `wilkin-barban/Portafolio`.
- README, contacto, enlaces de GitHub y dominios actualizados.
- Endpoint `/api/stats` usa la cuenta `wilkin-barban` y devuelve el conteo real de proyectos (6) separado de los repositorios públicos.
- Contadores de la portada y metadatos SEO/OG alineados con el contenido actual.
- Guía `Agents.md` actualizada para el nuevo propietario de GitHub.

### Eliminado

- Proyectos antiguos y sus capturas (`YouTube Downloader`, `Normalizador Audio`, `Photo Dedup`, `LiveChat Pro`, `WSL Manager Pro`, `AI Workspace Manager`).
- Enlaces al usuario anterior `wilkinbarban`.
- Antiguo `public/assets/og-cover.svg` reemplazado por el PNG 1280×640.

### Verificación

- `npm run check` y `npm test`: 24/24 tests OK.
- Galerías API validadas para los seis proyectos.
- Build Docker y despliegue en `portfolio-web` verificados.

[1.1.5]: https://github.com/wilkin-barban/Portafolio/releases/tag/v1.1.5
[1.1.4]: https://github.com/wilkin-barban/Portafolio/releases/tag/v1.1.4
[1.1.3]: https://github.com/wilkin-barban/Portafolio/releases/tag/v1.1.3
[1.1.2]: https://github.com/wilkin-barban/Portafolio/releases/tag/v1.1.2
[1.1.1]: https://github.com/wilkin-barban/Portafolio/releases/tag/v1.1.1
[1.1.0]: https://github.com/wilkin-barban/Portafolio/releases/tag/v1.1.0
