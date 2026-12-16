# Casos con datos reales

Los [laboratorios](../labs/) te dejan aprender con datos sintéticos, donde tú sabes cómo se fabricó la respuesta. Aquí se te acaba esa ventaja. Hay un caso por cada etapa del [programa](../README.md), con series abiertas del Banco Mundial para ocho países latinoamericanos, Chile entre ellos.

## Los seis casos

| Etapa | Caso | Pregunta | Qué vas a descubrir | Código |
|---|---|---|---|---|
| A · Preguntar (B01–B02) | [Riqueza y esperanza de vida](a-riqueza-y-esperanza-de-vida.md) | ¿Vive más la gente cuando su país se enriquece? | Una correlación de +0,79 que es de −0,02 al preguntar por cambios | [script](a-riqueza-y-esperanza-de-vida.py) |
| B · Medir (B03–B04) | [Desigualdad con huecos](b-desigualdad-con-huecos.md) | ¿Cuánto bajó la desigualdad en Chile? | De −0,4 a −14,2 puntos según los años que elijas | [script](b-desigualdad-con-huecos.py) |
| C · Explicar (B05–B08) | [Aspirantes y posiciones](c-aspirantes-y-posiciones.md) | ¿Hay sobreproducción de aspirantes a élite? | Lo que un proxy permite decir y lo que le atribuyes tú | [script](c-aspirantes-y-posiciones.py) |
| D · Simular (B09–B10) | [Población logística](d-poblacion-logistica.md) | ¿Cuál es el techo demográfico de Chile? | Ajustes excelentes con techos de 19 a 45 millones | [script](d-poblacion-logistica.py) |
| E · Comparar (B11, B13–B15) | [La década perdida](e-decada-perdida.md) | ¿Fue una misma crisis en ocho países? | Caídas de 2 % a 33 % y recuperaciones de 6 a 31 años | [script](e-decada-perdida.py) |
| F · Investigar (B12, B16) | [Multiverso de la inflación](f-multiverso-inflacion.md) | ¿Se asocia la inflación con menos crecimiento? | 36 análisis defendibles, con correlaciones de −0,43 a +0,21 | [script](f-multiverso-inflacion.py) |

## Cómo trabajar un caso

1. Lee hasta la pregunta y **escribe qué esperas encontrar** antes de seguir.
2. Ejecuta el script desde la raíz del repositorio. No necesita internet.

   ```bash
   MPLBACKEND=Agg uv run python casos/a-riqueza-y-esperanza-de-vida.py
   ```

   Cada uno tarda unos segundos y deja su figura en `outputs/` con el nombre `caso-<letra>-<slug>.png`. Esa carpeta no se versiona: la figura la generas tú.
3. Compara tu salida con la citada en el texto. Deberían coincidir.
4. Haz los tres ejercicios antes de abrir las soluciones.

## De dónde salen los datos

Fuente, URL exactas, fecha, licencia (CC BY 4.0) y advertencias están en [`data/open/README.md`](../data/open/README.md). Léelo al menos una vez: la mitad de los errores de estos casos se cometen antes de la primera línea de código.
