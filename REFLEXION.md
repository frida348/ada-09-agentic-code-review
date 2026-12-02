# Reflexión individual sobre ADA-09

Frida Pineda Alvarado, Ingeniería de Software, UADY.

1. **¿Qué encontró el revisor que el implementador no detectó?** El implementador anticipó que una coincidencia parcial podía provocar otra búsqueda. El revisor aisló y midió un caso donde eso se repite muchas veces. Con 16,384 caracteres `ß` y una consulta larga de `s`, la mediana fue de aproximadamente 317 ms. Así pude distinguir entre mencionar un costo en el reporte y tener evidencia para valorar su impacto.

2. **¿Qué hallazgo fue más difícil de clasificar?** El de rendimiento. El tiempo creció con el tamaño de las entradas de la prueba, pero el resultado fue correcto y el Change Request no definía una meta de latencia. La clasificación dependía de si esas entradas eran representativas para este buscador de nombres.

3. **¿Qué hallazgo rechacé o modifiqué y con qué evidencia?** Diferí CR03-R01, que fue el único hallazgo. La prueba empleó miles de caracteres repetidos y siempre devolvió la lista vacía esperada. Usé esa evidencia y el alcance de CR-03 para decidir que optimizar en este PR agregaría trabajo fuera de la corrección aprobada.

4. **¿Hubo pruebas verdes que daban falsa confianza?** Sí. Las tres pruebas heredadas pasaban cuando `search_names(["ß"], "s")` devolvía `["ß"]`. Después de agregar los casos de regresión, ejecutar la nueva suite contra la versión base produjo cinco fallos esperados. Ese contraste me mostró qué comportamiento había quedado sin cubrir.

5. **¿Qué API o dependencia verifiqué?** El revisor comprobó `str.casefold()` y `str.find()` en Python 3.12. La primera expande algunos caracteres y la segunda devuelve la posición dentro del texto plegado. El algoritmo debe traducir esa posición a los límites de la cadena original. También confirmó que es posible buscar otra ocurrencia desde el siguiente carácter, incluso cuando se solapa con la anterior.

6. **¿Qué regla de arquitectura resultó más útil?** La búsqueda pertenece a una función en memoria que recibe los nombres y la consulta. Esa restricción ayudó a confirmar que la regla estaba en `src/customer_search.py` y que podía probarse desde `search_names` con listas de entrada reales, sin dependencias de archivos, servicios o mocks.

7. **¿Qué pudo detectar un check determinista antes de la revisión?** La nueva prueba con `ß` y `s` detectó el falso positivo en la versión base. El verificador también habría detenido el flujo por un error de sintaxis o por faltar un archivo requerido del contrato. Una vez agregados los casos adecuados, el problema funcional se podía reproducir sin depender de una opinión del revisor.

8. **¿Qué siguió requiriendo criterio humano?** Decidir si la latencia observada justificaba ampliar el cambio. La medición describió un costo en una entrada concreta. Yo tuve que poner ese costo en contexto con los requisitos y el uso previsto del buscador.

9. **¿Qué deuda diferí?** Diferí optimizar la búsqueda de ocurrencias solapadas en entradas excepcionalmente largas. Si ese tipo de entrada pasa a formar parte de la carga real, volvería a medir y evaluaría un recorrido de una sola pasada, conservando la prueba de solapamiento.

10. **¿Qué reutilizaría en la Agentic Software Factory?** Reutilizaría el contrato de revisión, el verificador compartido por la máquina local y CI, y la tabla de trazabilidad del PR. Con esos tres artefactos podría seguir un criterio desde su definición hasta la prueba que lo comprueba y la decisión que lo cierra.

Redacté esta reflexión con asistencia de IA a partir de las pruebas, los reportes de ambos agentes y mis decisiones registradas.
