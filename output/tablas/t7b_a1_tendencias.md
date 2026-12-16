# T7b · A1 · Tendencias lineales propias por unidad

Modelo principal (efectos fijos de unidad y año, lluvia, trasvases de Miel I) con y sin `tendencia × unidad` (tendencia = año − 2000; pyfixest retira la tendencia colineal con los efectos fijos de año). Errores por sistema A; p convencional CRV1 (G − 1 gl) y WCR de Webb (9.999). Ituango (2 años) queda ajustada exactamente.

**Diagnóstico:** fracción de la varianza de D (después de efectos fijos y controles) que queda al agregar las tendencias propias.

| medida | etiqueta | var_D_tras_FE | var_D_tras_FE_y_tendencias | fraccion_que_queda |
|---|---|---|---|---|
| acum_pct | Acumulado (% del bosque 2000) | 1155.3748 | 51.9112 | 0.0449 |
| flujo_ha | Flujo del año (miles de ha) | 45.0436 | 39.8267 | 0.8842 |
| flujo_pct | Flujo del año (% del bosque 2000) | 14.1631 | 11.7168 | 0.8273 |

| medida | variante | termino | estimado | ee | t | p_conv | p_wcb | N | unidades | G |
|---|---|---|---|---|---|---|---|---|---|---|
| acum_pct | sin tendencias (principal T7) | b1 (filo) | -1.074 | 0.423 | -2.541 | 0.032 | 0.294 | 524 | 26 | 10 |
| acum_pct | sin tendencias (principal T7) | b2 (embalse − filo) | 1.421 | 0.924 | 1.539 | 0.158 | 0.214 | 524 | 26 | 10 |
| acum_pct | sin tendencias (principal T7) | b1 + b2 (embalse) | 0.347 | 1.229 | 0.282 | 0.784 | 0.779 | 524 | 26 | 10 |
| acum_pct | con tendencia propia por unidad | b1 (filo) | -4.431 | 1.911 | -2.319 | 0.046 | 0.017 | 524 | 26 | 10 |
| acum_pct | con tendencia propia por unidad | b2 (embalse − filo) | 8.766 | 1.456 | 6.019 | 0.000 | 0.010 | 524 | 26 | 10 |
| acum_pct | con tendencia propia por unidad | b1 + b2 (embalse) | 4.335 | 2.611 | 1.660 | 0.131 | 0.274 | 524 | 26 | 10 |
| flujo_ha | sin tendencias (principal T7) | b1 (filo) | 3.299 | 10.277 | 0.321 | 0.756 | 0.927 | 524 | 26 | 10 |
| flujo_ha | sin tendencias (principal T7) | b2 (embalse − filo) | -2.374 | 10.716 | -0.222 | 0.830 | 0.909 | 524 | 26 | 10 |
| flujo_ha | sin tendencias (principal T7) | b1 + b2 (embalse) | 0.925 | 1.761 | 0.525 | 0.612 | 0.683 | 524 | 26 | 10 |
| flujo_ha | con tendencia propia por unidad | b1 (filo) | 3.623 | 7.138 | 0.507 | 0.624 | 0.669 | 524 | 26 | 10 |
| flujo_ha | con tendencia propia por unidad | b2 (embalse − filo) | -2.627 | 8.078 | -0.325 | 0.752 | 0.714 | 524 | 26 | 10 |
| flujo_ha | con tendencia propia por unidad | b1 + b2 (embalse) | 0.996 | 1.448 | 0.687 | 0.509 | 0.566 | 524 | 26 | 10 |
| flujo_pct | sin tendencias (principal T7) | b1 (filo) | -0.382 | 6.784 | -0.056 | 0.956 | 0.947 | 524 | 26 | 10 |
| flujo_pct | sin tendencias (principal T7) | b2 (embalse − filo) | -1.150 | 12.142 | -0.095 | 0.927 | 0.906 | 524 | 26 | 10 |
| flujo_pct | sin tendencias (principal T7) | b1 + b2 (embalse) | -1.531 | 10.306 | -0.149 | 0.885 | 0.873 | 524 | 26 | 10 |
| flujo_pct | con tendencia propia por unidad | b1 (filo) | 1.002 | 4.459 | 0.225 | 0.827 | 0.864 | 524 | 26 | 10 |
| flujo_pct | con tendencia propia por unidad | b2 (embalse − filo) | 2.953 | 11.475 | 0.257 | 0.803 | 0.804 | 524 | 26 | 10 |
| flujo_pct | con tendencia propia por unidad | b1 + b2 (embalse) | 3.955 | 12.276 | 0.322 | 0.755 | 0.776 | 524 | 26 | 10 |
