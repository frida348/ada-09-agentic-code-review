# Registro de uso de IA

Frida Pineda Alvarado, Ingeniería de Software, UADY. 2 de diciembre de 2026.

| Etapa | Aporte de la IA | Decisión y evidencia |
| --- | --- | --- |
| Definición de CR-03 | Codex encontró que la búsqueda de `s` devolvía `ß` por la expansión a `ss`. | Autoricé corregir las coincidencias parciales y conservar las equivalencias completas. El alcance quedó registrado en [CHANGE_REQUEST.md](CHANGE_REQUEST.md). |
| Plan del implementador | Una sesión independiente de Codex propuso validar los límites de los caracteres originales y mantener la ruta directa para nombres sin expansiones. | Aprobé el plan en la conversación después de revisar los casos de prueba propuestos. El [reporte del implementador](results/coder-report.md) registra los pasos. |
| Implementación | El agente implementador propuso avanzar una posición después de una coincidencia parcial para considerar coincidencias solapadas. | Esa propuesta quedó incorporada dentro del alcance autorizado. El caso `sß` con la consulta `ss` comprueba que todavía se encuentra la coincidencia completa. |
| Verificación | Codex ejecutó el comando del repositorio sobre el commit candidato y guardó la salida de la suite. | Usé las seis pruebas y los checks del [reporte de verificación](results/verification-report.md) como condición para iniciar la revisión independiente. |
| Revisión independiente | Otra sesión de Codex contrastó la implementación con el contrato, comprobó las APIs en Python y midió un costo en entradas largas. | La evidencia y la clasificación opcional quedaron en el [reporte de revisión](results/review-report.md). |
| Decisión sobre CR03-R01 | Codex me presentó la medición, el comportamiento esperado y las alternativas. | Diferí la optimización por corresponder a entradas atípicas sin una meta de latencia definida. Autoricé la re-revisión y registré la deuda en [las decisiones](results/human-review-decisions.md). |
| Re-revisión y decisión final | El revisor verificó que los archivos de código y pruebas coincidían con el candidato, y volvió a ejecutar las comprobaciones. | Revisé el resultado comunicado en la conversación y elegí `READY FOR HUMAN MERGE` con cero hallazgos bloqueantes. El PR quedó abierto. [Evidencia del PR](results/PR_EVIDENCE.md) |

La asistencia de IA se usó para implementar, revisar, coordinar y redactar. Las decisiones humanas se registran conforme se toman en la conversación.
