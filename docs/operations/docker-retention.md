# Retención Docker del Portafolio: modo informe

El informe mira **solo** la imagen de la aplicación, en el repositorio Docker
local `portafolio-portfolio`. No etiqueta, despliega ni borra nada.

## Consultar qué se conserva

Desde la raíz del repositorio en el host de despliegue:

    python3 -B scripts/report-retention.py

- `current`: imagen del contenedor sano que realmente sirve la aplicación;
  no se deduce de `latest`.
- `previous_observed_images`: hasta tres imágenes distintas ya registradas
  con etiquetas `retention-YYYYMMDDTHHMMSSZ` en UTC. Las etiquetas de una
  misma imagen no cuentan como versiones independientes.
- `older_images_for_review_only`: excedentes para revisión, no autorización
  de borrado. Las etiquetas ajenas a la política se preservan.

El informe comprueba salud e identidad de Compose y se abstiene si detecta
cambios entre dos lecturas. Solo `latest` no equivale a un historial de
recuperación. No se atribuye espacio recuperable a imágenes huérfanas.

## Antes de conectar el informe al despliegue

1. Preservar el ID exacto del contenedor sano antes del primer build.
   Ensayar reemplazo y recuperación en una red interna, sin publicar puertos.
2. Verificar el proxy en ese ensayo. La configuración actual usa un upstream
   estático `portfolio:80`: al recrear el contenedor, Nginx podría conservar
   la dirección anterior aunque el nuevo contenedor esté sano. Validar un
   cambio que resuelva el nombre dinámicamente antes de tocar el proxy común.
3. En un despliegue autorizado, verificar la web a través de HTTPS antes de
   registrar el nuevo ID. Comparar los informes antes/después y conservar
   imágenes hasta contar con historial útil y con reversión probada.

Nginx, Certbot, la caché compartida, los volúmenes y la
[retención de logs del proxy](edge-observation.md) quedan fuera del informe.
