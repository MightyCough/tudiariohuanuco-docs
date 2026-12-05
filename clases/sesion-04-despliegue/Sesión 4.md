ASIGNATURA:
SEMINARIO DE TESIS III

Sesión 4:

Despliegue e Inicio de la
Solución Tecnológica
Unidad I · Semana 4 · Investigación aplicada · Enfoque cuantitativo · Nivel aplicativo · Diseño
preexperimental o cuasiexperimental

MBA Jenny Reynoso Palpa

19/09/2026

MBA JENNY REYNOSO PALPA

1

PERFIL METODOLÓGICO

Dónde encaja el despliegue en tu diseño
Tipo

Enfoque

Nivel

Diseño

Aplicada

Cuantitativo

Aplicativo

Pre / cuasiexperimental

Preexperimental (un grupo)

Cuasiexperimental (dos grupos)

G: O₁ → X → O₂

GE: O₁ → X → O₂
GC: O₃ → — → O₄

Hoy inicia X: lo que hagas hoy condiciona la validez de O₂.

Fuente: Hernández-Sampieri y Mendoza (2023).

19/09/2026

MBA JENNY REYNOSO PALPA

4

RUTA DE LA UNIDAD I

Semana 4: el puente entre la línea base y la
intervención
S1

S2

S3

S4

S5

Protocolo de
ejecución

Aplicación del
pretest

Línea base

Despliegue e
inicio

Implementación
sistemática

Tarea Académica 1 · lo que aporta esta sesión
Evidencias de instalación y configuración · Registro de capacitación · Informe de inicio de la intervención.

Criterio central de la TA1: rigurosidad de la medición inicial y cumplimiento de las condiciones técnicas,
metodológicas y éticas para iniciar la intervención.

19/09/2026

MBA JENNY REYNOSO PALPA

5

AGENDA

Contenidos de la sesión
1

El despliegue como inicio de X

5

Verificación funcional y pruebas

2

Ciclo de despliegue en 7 fases

6

Capacitación y soporte inicial

3

Entorno, instalación y versión

7

Protocolo y registro de inicio

4

Usuarios, roles, datos y seguridad

8

Evaluación, evidencias y taller

19/09/2026

MBA JENNY REYNOSO PALPA

6

IDEA FUERZA

El día que despliegas tu solución no es solo un
hito técnico: es el momento T₀ en que
comienza tu variable independiente.
Si X no llega completa, estable e igual para todos los participantes, el postest no medirá el
efecto de tu solución, sino el efecto de sus fallas.

19/09/2026

MBA JENNY REYNOSO PALPA

7

FUNDAMENTO

¿Qué es el despliegue en una tesis aplicada?

Validez interna

Definición operativa

Misma versión y condiciones para todos.

Conjunto planificado de actividades para instalar,
configurar, verificar y poner en uso real la
solución tecnológica ante los participantes, bajo
condiciones controladas y documentadas.

Fidelidad
Se ejecuta tal como indica el protocolo.

Ética
Uso seguro, voluntario y con datos protegidos.

Fuente: adaptado de Pressman y Maxim (2020) y Kim et al. (2021).

19/09/2026

MBA JENNY REYNOSO PALPA

8

EL DESPLIEGUE EN EL DISEÑO

La sesión 4 abre la intervención X
X · Intervención

O₁
Pretest
(S2)

S4
Despliegue

S5
Uso

O₂
S6
Monitoreo

Postest
(S7)

Antes de T₀

En T₀

Después de T₀

Entorno listo, versión congelada,
usuarios creados, capacitación
completa.

Acta de inicio firmada: fecha,
hora, participantes y
condiciones.

Registro de uso, incidencias y
soporte: insumos de fidelidad.

Fuente: adaptado de Hernández-Sampieri y Mendoza (2023).

19/09/2026

MBA JENNY REYNOSO PALPA

9

PROCEDIMIENTO

Ciclo de despliegue en 7 fases
1

2

3

4

5

6

7

Preparar el
entorno

Instalar o
desplegar

Configurar

Verificar

Capacitar

Probar con
usuarios

Registrar el
inicio

Matriz de roles

Ficha
funcional

Registro de
capacitación

Log de
pruebas

Acta de inicio
(T₀)

Checklist de
requisitos

Acta de
instalación

Regla del jurado: fase sin evidencia = fase no realizada. Cada paso debe dejar un documento, captura
o registro verificable.

Fuente: adaptado de Kim et al. (2021) y DORA (2024).

19/09/2026

MBA JENNY REYNOSO PALPA

10

FASE 1 · FORMATO 01

Preparación del entorno
Componente

Qué verificar

Evidencia

Servidor / hosting

CPU, RAM, disco, SO y runtime

Ficha técnica

Red y dominio

Conectividad, dominio y SSL (HTTPS)

Prueba de acceso

Base de datos

Motor, versión, usuario y respaldo

Script y backup

Equipos de usuarios

Navegador, SO móvil y conectividad

Inventario de equipos

Autorizaciones

Permiso de TI y del área usuaria

Oficio o correo

Verifica el entorno en el lugar real de uso (laboratorio, oficina, celulares de los participantes), no solo en
tu computadora.

19/09/2026

MBA JENNY REYNOSO PALPA

11

FASE 2

Instalación: modalidades de despliegue
Web en la nube

Servidor local

Hosting, VPS o PaaS con URL pública y HTTPS.
Evidencia: URL, captura del panel y versión
desplegada.

Instalación en el servidor de la institución, acceso
por red interna. Evidencia: acta firmada por TI.

Aplicación móvil

Escritorio, IoT o chatbot

APK firmado o distribución por tienda o prueba
cerrada. Evidencia: número de build y lista de
dispositivos.

Instalador, dispositivo o canal configurado.
Evidencia: registro de instalación y fotos
autorizadas.

19/09/2026

MBA JENNY REYNOSO PALPA

12

FASE 2 · BUENAS PRÁCTICAS

Versión estable y trazable
Control de versiones
Etiqueta la versión evaluada (p. ej. v1.0.0).

Pruebas y producción no comparten base de datos.

Congela la versión durante la
intervención

Respaldo previo

Cambiar funciones a mitad del experimento altera X.
Solo se corrigen fallas, registradas como incidencia.

Ambientes separados

Copia completa y prueba de restauración.

Fuente: Kim et al. (2021); DORA (2024).

19/09/2026

MBA JENNY REYNOSO PALPA

13

FASE 3 · FORMATO 03

Usuarios y roles (RBAC)
Rol

Quién lo asume

Permisos principales

Administrador

Tesista o área de TI

Configuración, usuarios y respaldos

Supervisor

Jefe del área usuaria

Reportes y aprobaciones

Usuario operativo

Participantes del GE

Registrar y consultar según su función

Consulta

Asesor o auditor

Solo lectura de registros

Mínimo privilegio: cada rol accede
solo a lo que necesita.

Cuentas individuales: nunca compartidas, para trazar
el uso de cada participante.

Fuente: ISO/IEC (2022), controles 5.15, 5.18 y 8.2 del anexo A.

19/09/2026

MBA JENNY REYNOSO PALPA

14

FASE 3 · CONFIGURACIÓN

Del participante codificado al usuario
Código
P01 … Pn
(desde S1)

Cuenta
usuario u_p01

Logs de uso

Bases de datos

accesos y acciones
por código

pretest y postest
vinculados

La tabla código ↔ identidad se guarda cifrada, separada y con acceso solo del investigador. En informes
y capturas usa únicamente códigos.

Así podrás relacionar la intensidad de uso de cada participante con su cambio entre pretest y postest.

Fuente: Ministerio de Justicia y Derechos Humanos [MINJUSDH] (2024).

19/09/2026

MBA JENNY REYNOSO PALPA

15

FASE 3 · CONFIGURACIÓN

Carga de datos iniciales
Datos maestros

Migración

Datos de prueba

Catálogos, áreas, productos,
tablas de parámetros.

Datos históricos validados:
conteo origen = conteo destino.

Se eliminan antes de T₀ para no
contaminar la medición.

Control de carga

Resultado esperado

Conteo de registros

Origen = destino

Duplicados y vacíos

0 en campos obligatorios

Integridad referencial

Sin registros huérfanos

19/09/2026

MBA JENNY REYNOSO PALPA

16

SEGURIDAD Y PROTECCIÓN DE DATOS

Seis controles mínimos antes de T₀
Autenticación

Cifrado

Respaldos

Contraseñas robustas y cambio
en el primer ingreso.

HTTPS/TLS y contraseñas con
hash (p. ej. bcrypt).

Copia automática y prueba de
restauración.

Auditoría

Datos personales

Ética

Logs de acceso y de acciones
críticas.

Ley N.° 29733 y su reglamento;
consentimiento informado.

Confidencialidad y uso exclusivo
para la investigación.

Fuentes: Temoshok et al. (2025); OWASP Foundation (2021); MINJUSDH (2024).

19/09/2026

MBA JENNY REYNOSO PALPA

17

FASE 4 · FORMATO 04

Ficha de verificación funcional
Código

Funcionalidad

Resultado esperado

Estado

RF01

Inicio de sesión por rol

Acceso según permisos

Conforme

RF02

Registro de [transacción]

Se guarda y se lista

Conforme

RF03

Consulta o búsqueda

Respuesta en [__] s

Conforme

RF04

Reporte

Genera PDF o Excel

Conforme

RF05

Respaldo

Restauración exitosa

Conforme

Criterio de inicio: 100 % de requisitos críticos «Conforme»; si no, se posterga T₀.

Fuente: adecuación funcional según ISO/IEC (2023).

19/09/2026

MBA JENNY REYNOSO PALPA

18

FASE 6 · FORMATO 05

Pruebas iniciales antes de iniciar
Humo

Funcionales

Aceptación

Carga básica

El sistema inicia y las
funciones clave
responden.

Casos de prueba por
cada requisito crítico.

Usuarios reales
validan con tareas
reales.

Usuarios concurrentes
previstos sin caídas.

Registra cada prueba
ID del caso · fecha · pasos · resultado esperado · resultado obtenido · responsable · evidencia (captura).

Fuente: International Software Testing Qualifications Board [ISTQB] (2023).

19/09/2026

MBA JENNY REYNOSO PALPA

19

FASE 5

Capacitación: cuatro principios
Estandarizada
Mismo contenido, duración e instructor para todo el
grupo experimental.

Práctica

Documentada
Asistencia, duración y evaluación de comprensión.

Neutral
No enseñar las respuestas del instrumento ni inducir
expectativas.

Aprender haciendo con casos del propio
contexto.

En el diseño cuasiexperimental, el grupo de comparación no recibe la capacitación en la solución:
mantiene su procedimiento habitual.

Fuente: Hernández-Sampieri y Mendoza (2023).
19/09/2026

MBA JENNY REYNOSO PALPA

20

FASE 5 · CAPACITACIÓN PARTICIPATIVA

Secuencia sugerida de una sesión

10

20

30

30

10

min
Encuadre

min
Demostración

min
Práctica guiada

min
Simulación de
uso

min
Evaluación y
dudas

Materiales

Resultado

Manual de usuario, video corto y guía rápida de una
página.

≈ 100 min por grupo; repetir para quienes falten.

19/09/2026

MBA JENNY REYNOSO PALPA

21

EVIDENCIA · FORMATO 06

Registro de capacitación

Código

Fecha y hora

Duración

Ejercicio

Firma

P01

[dd/mm] 09:00

100 min

Aprobado

✓

P02

[dd/mm] 09:00

100 min

Aprobado

✓

P03

[dd/mm] 15:00

100 min

Recupera

—

100 %

≥ [80] %

de participantes del GE capacitados antes de T₀

aprueba el ejercicio práctico (meta del tesista)

19/09/2026

MBA JENNY REYNOSO PALPA

22

SOPORTE INICIAL · FORMATO 07

Niveles de atención de incidencias
Prioridad

Ejemplo

Respuesta

Crítica

Sistema caído o sin acceso

<2h

Alta

Falla una función clave

<8h

Media

Error con alternativa de uso

< 24 h

Baja

Duda o sugerencia de mejora

< 72 h

Canales: mesa de ayuda por correo, mensajería o
formulario, con horario publicado.

Toda incidencia se registra: insumo de
la Sesión 6 (fidelidad).

Fuentes: DORA (2024); Kim et al. (2021).

19/09/2026

MBA JENNY REYNOSO PALPA

23

PROTOCOLO · FORMATO 08

La «dosis» de la solución tecnológica

[__] sem.

[__] / sem.

[__] min

Duración total de la intervención

Frecuencia de uso esperada

Intensidad por sesión o tareas

También define

Por qué importa

Tareas a realizar, responsables, registros
automáticos (logs) y criterios de abandono.

Es la «dosis» de X: sin ella no podrás demostrar
fidelidad ni explicar resultados.

19/09/2026

MBA JENNY REYNOSO PALPA

24

COMUNICACIÓN

Condiciones de uso para los participantes
Condiciones operativas

Condiciones éticas

Horario de disponibilidad del sistema

Qué datos se registrarán (logs)

Tareas que deberá realizar cada participante

Confidencialidad y uso de códigos

Canal y horario de soporte

No compartir cuentas ni contraseñas

Duración de la intervención

Derecho a retirarse sin perjuicio

Comunícalas por escrito (guía de uso o carta) y verbalmente al cierre de la capacitación; guarda la
constancia.

Fuentes: Congreso de la República (2011); MINJUSDH (2024).

19/09/2026

MBA JENNY REYNOSO PALPA

25

REGISTRO FORMAL · FORMATOS 02 Y 09

Acta de instalación y acta de inicio
Acta de instalación

Acta de inicio (T₀)

Fecha, lugar y responsables

Fecha y hora de inicio

Versión, URL o servidor

Participantes por código y grupo

Componentes instalados

Capacitación completada

Pruebas realizadas

Condiciones comunicadas

Conformidad y firmas

Soporte asignado y firmas

19/09/2026

MBA JENNY REYNOSO PALPA

26

EJEMPLO APLICADO

Cronograma de despliegue hacia T₀

Día −7

Día −5

Día −3

Día −2

Día −1

Día 0

Preparar entorno

Instalar y
configurar

Verificación
funcional

Capacitación

Prueba con
usuarios

Acta de inicio T₀

Cronograma ilustrativo: ajusta los días a tu contexto, pero conserva el orden. Nunca inicies T₀ sin
verificación ni capacitación.

19/09/2026

MBA JENNY REYNOSO PALPA

27

EVALUACIÓN

Instrumentos de evaluación de la sesión

Lista de cotejo de despliegue

Cumplimiento de cada fase

Acta de instalación

Instalación conforme y firmada

Registro de capacitación

Asistencia y comprensión

Ficha de verificación funcional

Operatividad de requisitos

Rúbrica del informe inicial

Calidad del informe de inicio

19/09/2026

MBA JENNY REYNOSO PALPA

28

INSTRUMENTO · FORMATO 01

Lista de cotejo de despliegue (modelo)

01

Entorno verificado en el lugar de uso

Sí ☐ No
☐

06

Requisitos críticos conformes

Sí ☐ No
☐

02

Versión etiquetada y congelada

Sí ☐ No
☐

07

Respaldo y restauración probados

Sí ☐ No
☐

03

Usuarios individuales por código

Sí ☐ No
☐

08

100 % del GE capacitado

Sí ☐ No
☐

04

Roles con mínimo privilegio

Sí ☐ No
☐

09

Condiciones de uso comunicadas

Sí ☐ No
☐

05

Datos de prueba eliminados

Sí ☐ No
☐

10

Acta de inicio firmada

Sí ☐ No
☐

19/09/2026

MBA JENNY REYNOSO PALPA

29

INSTRUMENTO · FORMATO 10

Rúbrica del informe inicial (20 puntos)
5 pts

Solución operativa, configurada y accesible

3 pts

Seguridad, usuarios y roles

4 pts

Capacitación documentada

5 pts

Protocolo y registro formal de inicio

3 pts

Redacción y evidencias

Logrado

En proceso

Inicio

17 a 20 puntos

11 a 16 puntos

0 a 10 puntos

19/09/2026

MBA JENNY REYNOSO PALPA

30

PRODUCTO DE LA SESIÓN

Estructura del informe inicial
1

Datos generales y versión

6

Verificación funcional

2

Descripción de la solución

7

Capacitación

3

Entorno e instalación

8

Protocolo y condiciones de uso

4

Usuarios, roles y datos

9

Registro de inicio (T₀)

5

Seguridad y protección de datos

10

Incidencias iniciales y anexos

Alimenta la Tarea Académica 1 y los anexos 13 a 16 del informe final.

Fuente: American Psychological Association [APA] (2020).
19/09/2026

MBA JENNY REYNOSO PALPA

31

MIRADA DEL JURADO

Errores frecuentes que observa el jurado

Desplegar sin pruebas
y corregir durante la
intervención.

Capacitación desigual
entre participantes o grupos.

19/09/2026

Cambiar funciones
a mitad del experimento.

T₀ sin acta
inicio no documentado ni
firmado.

MBA JENNY REYNOSO PALPA

Cuentas compartidas
sin trazabilidad por participante.

Evidencias expuestas
con nombres o datos personales.

32

ACTIVIDAD EN AULA

Taller de despliegue: 90 minutos
1

Completa la lista de cotejo de tu proyecto

15 min

2

Elabora tu matriz de usuarios y roles

15 min

3

Simulación: capacita a un compañero

20 min

4

Aplica tu ficha de verificación funcional

20 min

5

Retroalimentación docente y ajustes

20 min

19/09/2026

MBA JENNY REYNOSO PALPA

33

SÍNTESIS

Ideas clave de la sesión

X comienza en T₀

Igual para todos

El despliegue es parte del diseño, no un trámite
técnico.

Misma versión, capacitación y condiciones de uso.

Seguro y trazable

Todo se evidencia

Cuentas por código, roles y datos protegidos.

Actas, registros y fichas sostienen tu TA1.

19/09/2026

MBA JENNY REYNOSO PALPA

34

MATERIAL PARA EL ESTUDIANTE

Kit de guía y formatos en Excel

00 Guía del estudiante

01 Lista de cotejo

02 Acta de instalación

03 Matriz de roles

04 Verificación funcional

05 Pruebas iniciales

06 Registro de capacitación

07 Registro de incidencias

08 Protocolo y condiciones

09 Acta de inicio T₀

10 Rúbrica del informe

11 Tablero «¿Listo para T₀?»

Archivo: Sesion4_Kit_Formatos_Despliegue.xlsx. Cada hoja es un formato imprimible; las actas se
firman y se escanean en PDF.

19/09/2026

MBA JENNY REYNOSO PALPA

35

MATERIAL PARA EL ESTUDIANTE

Cómo usar el kit de formatos

1

Llena solo las celdas amarillas. Las celdas blancas tienen fórmulas: se calculan solas.

2

Reemplaza la fila de ejemplo. La fila azul en cursiva muestra cómo registrar cada dato.

3

Usa códigos, nunca nombres. P01, P02…: protege los datos personales (Ley N.° 29733).

4

Revisa el tablero de la hoja 11. Debe mostrar «LISTO PARA INICIAR» antes de firmar el acta T₀.

5

Nombra tus evidencias. TA1_S4_Apellido_N.°formato_descripcion.pdf

19/09/2026

MBA JENNY REYNOSO PALPA

36

PARA LA PRÓXIMA SESIÓN

Tarea: evidencias del despliegue

Entregables técnicos

Entregables de inicio

Evidencias de instalación y configuración

Registro de capacitación

Matriz de usuarios y roles

Acta de inicio (T₀) firmada

Ficha de verificación funcional

Informe inicial y Excel completo

Próxima sesión (Semana 5): implementación sistemática de la solución: duración, frecuencia,
intensidad y registro de uso.

19/09/2026

MBA JENNY REYNOSO PALPA

37

REFERENCIAS · APA 7.ª EDICIÓN

Referencias
American Psychological Association. (2020). Publication manual of the American Psychological Association (7th
ed.). https://doi.org/10.1037/0000165-000
Congreso de la República. (2011, 3 de julio). Ley N.° 29733, Ley de Protección de Datos Personales. Diario Oficial
El Peruano.
DevOps Research and Assessment. (2024). Accelerate State of DevOps Report 2024. Google Cloud.
https://dora.dev/research/2024/dora-report/
Hernández-Sampieri, R., & Mendoza, C. P. (2023). Metodología de la investigación: Las rutas cuantitativa,
cualitativa y mixta (2.ª ed.). McGraw-Hill Interamericana.
International Organization for Standardization & International Electrotechnical Commission. (2022). Information
security, cybersecurity and privacy protection — Information security management systems — Requirements
(ISO/IEC Standard No. 27001:2022). https://www.iso.org/standard/27001
International Organization for Standardization & International Electrotechnical Commission. (2023). Systems and
software engineering — Systems and software Quality Requirements and Evaluation (SQuaRE) — Product quality
model (ISO/IEC Standard No. 25010:2023). https://www.iso.org/standard/78176.html

19/09/2026

MBA JENNY REYNOSO PALPA

38

REFERENCIAS · APA 7.ª EDICIÓN

Referencias
International Software Testing Qualifications Board. (2023). Certified Tester Foundation Level syllabus (v4.0).
https://istqb.org/certifications/certified-tester-foundation-level-ctfl-v4-0/
Kim, G., Humble, J., Debois, P., Willis, J., & Forsgren, N. (2021). The DevOps handbook: How to create world-class
agility, reliability, & security in technology organizations (2nd ed.). IT Revolution Press.
Ministerio de Justicia y Derechos Humanos. (2024, 30 de noviembre). Decreto Supremo N.° 016-2024-JUS, que
aprueba el Reglamento de la Ley N.° 29733, Ley de Protección de Datos Personales. Diario Oficial El Peruano.
OWASP Foundation. (2021). OWASP Top 10:2021. https://owasp.org/Top10/
Pressman, R. S., & Maxim, B. R. (2020). Software engineering: A practitioner’s approach (9th ed.). McGraw-Hill
Education.
Temoshok, D., Choong, Y.-Y., Regenscheid, A., Galluzzo, R., Fenton, J., Richer, J., & Lefkovitz, N. (2025). Digital
identity guidelines: Authentication and authenticator management (NIST Special Publication 800-63B-4). National
Institute of Standards and Technology. https://doi.org/10.6028/NIST.SP.800-63B-4

19/09/2026

MBA JENNY REYNOSO PALPA

40

19/09/2026

MBA JENNY REYNOSO PALPA

41

19/09/2026

MBA JENNY REYNOSO PALPA

42

