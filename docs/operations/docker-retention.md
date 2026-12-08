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
2. Verificar el proxy en ese ensayo. El alias `portfolio-app-origin` se
   resuelve mediante el DNS interno de Docker y se usa solo en la ruta del
   Portafolio. Evita reutilizar un nombre ya configurado como destino estático
   dentro de Nginx. Antes de activar el cambio, confirma que el alias existe en
   la red compartida y que Nginx acepta la configuración. El DNS dinámico
   permite recuperar la ruta al vencer la caché, no garantiza cero interrupción.
3. En un despliegue autorizado, verificar la web a través de HTTPS antes de
   registrar el nuevo ID. Comparar los informes antes/después y conservar
   imágenes hasta contar con historial útil y con reversión probada.

Nginx, Certbot, la caché compartida, los volúmenes y la
[retención de logs del proxy](edge-observation.md) quedan fuera del informe.

## Evidencia del alias

En una red Docker interna se ensayaron los modos modular y monolítico,
ambos con HTTP y HTTPS (certificados sintéticos). En los cuatro modos,
la portada, el JavaScript y el endpoint de salud respondieron tras reemplazar
la aplicación y tras volver a la imagen inicial, usando una IP distinta cada
vez y sin recargar los proxies de ensayo. Las rutas del widget y de Trindade,
y la de RMA en modo modular, conservaron su destino simulado. También se
comprobó el desafío ACME y la redirección a HTTPS en los modos con TLS.

La reanudación por DNS puede tardar lo que quede de la caché. Espera la
verificación pública de HTTPS antes de declarar sano el despliegue. No
recargues el proxy con la configuración nueva hasta comprobar que el alias
responde dentro de su red; guarda la configuración anterior para poder
volver a cargarla si la transición falla.
