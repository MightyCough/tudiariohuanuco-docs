#import "../metadata.typ": *
#import "../estilos.typ": tabla_apa, figura_apa

= CAPÍTULO I: PLANTEAMIENTO DEL PROBLEMA

== 1.1 Descripción del Problema

La disponibilidad de datos es un atributo crítico de calidad en las plataformas de reservas en línea, donde miles de usuarios compiten por un número limitado de cupos en ventanas de tiempo muy cortas (ISO/IEC 25010:2023). Cuando la arquitectura procesa cada solicitud de forma síncrona, los picos de tráfico generan bloqueos de escritura, tiempos de espera prolongados y pérdida de transacciones.

Reservalia, plataforma ficticia utilizada en este ejemplo, registró durante su campaña de apertura una concentración de solicitudes en los primeros minutos, con una tasa de error en la persistencia superior al 4 %. Este documento es un mockup: todos los datos, nombres e instituciones son inventados con fines de demostración de la herramienta apa7pub.

== 1.2 Formulación del Problema

=== 1.2.1 Problema General

¿En qué medida una cola de tareas asíncrona produce efecto en la disponibilidad de datos de la plataforma Reservalia, Ciudad Ejemplo 2026?

== 1.3 Objetivos

=== 1.3.1 Objetivo General

Determinar el efecto de una cola de tareas asíncrona en la disponibilidad de datos de la plataforma Reservalia, Ciudad Ejemplo 2026.

== 1.4 Justificación

La investigación se justifica por su valor práctico, pues ofrece evidencia empírica para equipos pequeños que deben decidir entre mantener un monolito síncrono, incorporar procesamiento asíncrono o migrar a microservicios, con costos operativos muy distintos (Richardson, 2018).

== 1.5 Limitaciones

- Los datos provienen de un script de carga y no de usuarios reales.
- Se evaluó una sola plataforma en un único entorno de pruebas.
