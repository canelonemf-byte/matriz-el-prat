# Iniciativas ciudadanas — 2026-12-07 (BORRADOR)

Generado automáticamente a partir de datos oficiales descargados. No se ha presentado nada ante el Ajuntament: cualquier presentación la decide y la hace Lázaro López Paz. Autoría: Lázaro López Paz, El Prat de Llobregat, con asistencia de IA. CC BY 4.0.

## Resumen
IA no disponible (HTTPError); iniciativas generadas por reglas.

## Cambios desde la última ejecución
- `contratos_a_revisar`: 81 → 85
- `contratos_unicos_2024_mas`: 4602 → 4659
- `menores_repetidos`: 26 → 27


### R1. Recuperar el presupuesto de formación del personal
- **Dato:** Concepto 160200: 68.611 € (2025) → 15.414 € (2026). presupuesto inicial
- **Propuesta:** Pedir en el Pleno o por instancia que la formación vuelva al menos al nivel de 2025 mediante modificación presupuestaria, priorizando atención ciudadana y digitalización de trámites.
- **Base legal:** TREBEP art. 14.g; TRLRHL arts. 177-182 (modificaciones de crédito)
- **Impacto estimado:** Coste: 53.197 € (diferencia entre ambos años)
- **Fuente:** https://analisi.transparenciacatalunya.cat/d/4g9s-gzp6
- **Estado:** propuesta (pendiente de decisión del usuario)

### R2. Destinar parte del superávit a inversiones financieramente sostenibles con beneficio directo para los vecinos
- **Dato:** Sobrante (derechos − obligaciones) 2025: 13.232.683 €; suma últimos 5 años: 35.617.343 €
- **Propuesta:** Solicitar que el Ajuntament publique el remanente de tesorería y un plan de inversiones financieramente sostenibles (eficiencia energética, accesibilidad, digitalización de servicios), con indicadores de tiempo de servicio.
- **Base legal:** LOEPSF art. 32 y DA 6ª; TRLRHL DA 16ª
- **Impacto estimado:** No calculable hasta conocer el remanente de tesorería (pendiente)
- **Fuente:** https://analisi.transparenciacatalunya.cat/d/ytva-5kp3
- **Estado:** propuesta (pendiente de decisión del usuario)

### R3. Publicar en el portal la ejecución trimestral del presupuesto y la ejecución de convenios
- **Dato:** 10 obligaciones de transparencia sin documento propio (solo_enlace/sin_documentos/no_encontrado) a fecha de la revisión
- **Propuesta:** Preparar BORRADOR de solicitud de acceso a la información y de queja ante la GAIP si no se responde en plazo.
- **Base legal:** Llei 19/2014 arts. 11, 14 y 18; Ley 19/2013 art. 8
- **Impacto estimado:** Sin coste económico relevante; mejora el control ciudadano
- **Fuente:** inventario_obligaciones.yaml
- **Estado:** propuesta (pendiente de decisión del usuario)

## ⚠ Alerta de datos (revisión del 07-12-2026)
La fuente oficial ytva-5kp3 (liquidación) devuelve ahora `import` y `euros_habitant` como enteros ×100 (p. ej. 2025 IN = 14.260.037.105 frente a 142.600.371,05 € en la descarga del 23-11-2026; mismas 463 filas). Las cifras de ingresos, gastos, saldo y sobrantes de este informe y del de 2026-12-01 están por tanto infladas ×100: el sobrante 2025 correcto es ≈13.232.683 € (no 1.323.268.317 €). Corrección pendiente de confirmación de Lázaro (normalizar la escala en app/fetchers.py f_liquidacio).

> **Corrección 16-12-2026 (A1):** la fuente ytva-5kp3 llegó con importes ×100 en este ciclo. Las cifras de liquidación de este informe están divididas por 100 y verificadas contra la descarga oficial del 16-12-2026 (sobrante 2025 = 13.232.683,17 €; suma 5 años = 35.617.342,92 €). Corregido en app/fetchers.py (normalizar_escala_liquidacion).
