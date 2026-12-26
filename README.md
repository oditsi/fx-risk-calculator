# Calculadora de riesgo de tipo de cambio

Herramienta sencilla en Python para empresas y estudiantes de finanzas internacionales. Si vas a **cobrar o pagar en una divisa extranjera** dentro de unos meses, te muestra cuánto te juegas por las variaciones del tipo de cambio y qué pasaría si te cubres con un **forward**.

Calcula:

- El **tipo forward teórico** por paridad cubierta de tipos de interés.
- Los euros que cobrarías o pagarías **sin cubrirte** en varios escenarios de tipo de cambio (−20 %, −10 %, −5 %, 0 %, +5 %, +10 %, +20 %).
- Los euros que cobrarías o pagarías **con el forward** (importe fijo) y la diferencia en cada escenario.

No necesita instalar ninguna librería: solo Python 3.

## Cómo usarlo

1. Instala [Python 3](https://www.python.org/downloads/).
2. Descarga `riesgo_divisa.py`.
3. Ejecútalo en una terminal:

```
python riesgo_divisa.py
```

4. Responde a las preguntas: divisa, si cobras o pagas, importe, tipo de contado, plazo y tipos de interés.

## Ejemplo

Una empresa española va a cobrar 100.000 USD dentro de 6 meses. EUR/USD hoy = 1,08; tipo del euro 2 %; tipo del dólar 4 %.

```
Tipo forward EUR/USD a 6 meses: 1,0907
Con forward cobras seguro: 91.684,82 €
Al tipo de hoy serían:     92.592,59 €

Escenarios si NO te cubres (variación del EUR/USD):
  Var.      Tipo       Sin cubrir      Con forward       Diferencia  Mejor opción
  -20%    0,8640     115.740,74 €      91.684,82 €      24.055,92 €  sin cubrir
  -10%    0,9720     102.880,66 €      91.684,82 €      11.195,84 €  sin cubrir
   -5%    1,0260      97.465,89 €      91.684,82 €       5.781,06 €  sin cubrir
   +0%    1,0800      92.592,59 €      91.684,82 €         907,77 €  sin cubrir
   +5%    1,1340      88.183,42 €      91.684,82 €      -3.501,40 €  forward
  +10%    1,1880      84.175,08 €      91.684,82 €      -7.509,74 €  forward
  +20%    1,2960      77.160,49 €      91.684,82 €     -14.524,33 €  forward
```

Si el euro se aprecia más de un 5 %, la empresa habría perdido más de 3.500 € por no cubrirse.

## Fórmulas

Cotización EUR/XXX = unidades de divisa extranjera por 1 euro.

**Tipo forward** (paridad cubierta de tipos de interés, interés simple):

F = S · (1 + r_ext · t) / (1 + r_eur · t)

donde S es el tipo de contado, r_ext y r_eur los tipos de interés anuales y t el plazo en años.

**Importe en euros** = importe en divisa / tipo de cambio.

## Limitaciones

- Usa un tipo forward teórico; el que ofrezca un banco incluirá su margen.
- Los escenarios son variaciones fijas, no una predicción del mercado.
- Herramienta educativa: no es asesoramiento financiero.

## Ideas para mejorarlo

- Descargar automáticamente los tipos de cambio de referencia del BCE
- Comparar el forward con opciones sobre divisas
- Exportar los resultados a Excel
- Gráfico de resultados por escenario

¡Las sugerencias y contribuciones son bienvenidas!
