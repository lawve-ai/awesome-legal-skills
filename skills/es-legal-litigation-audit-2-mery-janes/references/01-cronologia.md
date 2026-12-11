# Módulo 01 — Cronología procesal y probatoria
Adaptación del enfoque de Chronology Builder (Andrew Bird; MIT en ficha y encabezado del original, Apache-2.0 en su README).

1. Inventariar fuentes con identificador estable D001, D002, etc., versión, fecha, páginas legibles, procedencia y restricciones de acceso. Registrar documentos inaccesibles. No asumir autorización sobre documentación reservada; separar material sensible de la versión compartible.
2. Extraer eventos con identificador H001 y distinguir fecha del hecho, emisión documental, recepción/notificación y efectos. Usar ISO 8601 cuando sea posible; conservar fecha literal y precisión (día, mes, intervalo, desconocida). No elegir una fecha si las fuentes discrepan.
3. Registrar actor, acción, objeto, fuente exacta (documento, página o apartado), extracto breve pertinente y estado epistémico. No tratar una nómina emitida como prueba automática de pago ni una alegación como hecho probado.
4. Consolidar duplicados solo si coinciden sujeto, evento y contexto; conservar todas las fuentes. Vincular versiones contradictorias sin borrar ninguna. Marcar hechos favorables, adversos y neutros respecto a cada pretensión, no al sesgo deseado.
5. Asociar cada hecho a P001 (pretensión o excepción) y a los requisitos jurídicos pertinentes; registrar lagunas, prueba disponible, prueba que falta y posible vía de obtención lícita.
6. Separar cronología procesal de material. Para posibles plazos registrar acto desencadenante, notificación, regla, días hábiles/naturales, suspensiones/interrupciones, calendario y fecha de corte. No declarar vencimiento definitivo sin verificar régimen aplicable y datos necesarios.
7. Si existe cronología anterior, emitir delta altas/cambios/bajas con razón, mantener identificadores y conservar versiones originales.

Salida: tabla de hechos, tabla de actuaciones, conflictos, lagunas, mapa hecho-prueba-pretensión y alertas de plazo. No importar CPR 31.22 ni categorías inglesas de privilege. Aplicar el marco español de confidencialidad y secreto profesional previa verificación.

## Integridad de entrada v0.8.0
Crear una tabla literal de entrada (ID, dato, origen, alcance) antes de ordenar los hechos. Registrar separadamente fecha del documento, emisión, intento de entrega, recepción/conocimiento, efectos y acceso; no completar una columna a partir de otra. «Sin acuse» describe falta de constancia, no inexistencia de recepción, negativa a firmar ni ausencia de forma escrita. Una fecha sin año no permite determinar día hábil. No confundir fecha de auditoría con fecha del expediente. Registrar hechos estipulados en un supuesto como datos del supuesto, no documentalmente acreditados. Si una contradicción exige revisar un dato expresamente facilitado, mantener el original y crear un escenario alternativo identificado.
