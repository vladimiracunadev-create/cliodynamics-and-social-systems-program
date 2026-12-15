# Glosario conceptual

### Fenómeno histórico, mecanismo y modelo (C001)
La cliodinámica convierte explicaciones de largo plazo en hipótesis que pueden contrastarse con registros de múltiples sociedades. No reemplaza la interpretación histórica: la complementa con medición y modelos. Un mecanismo es un proceso que conecta una causa con un resultado; un modelo es una representación limitada de ese proceso.
**Ejemplo simple:** Una hipótesis propone que el deterioro del salario real precede a la pérdida de legitimidad; una alternativa atribuye ambas variables a un shock de precios.
[Clase](../curriculum/B01-fundamentos-y-epistemologia/C001-introduccion-a-la-cliodinamica.md)

### Método comparativo y contrafactual (C002)
La cliometría aplica métodos económicos y estadísticos a la historia; la cliodinámica enfatiza mecanismos de cambio y retroalimentación. La sociología histórica explora instituciones y poder; la antropología añade contexto cultural. Una comparación válida precisa qué se mantiene comparable y qué cambia.
**Ejemplo simple:** Dos ciudades ganan población pero solo una aumenta burocracia. Comparar la mera población no prueba que sea causa necesaria ni suficiente.
[Clase](../curriculum/B01-fundamentos-y-epistemologia/C002-historia-cliometria-y-ciencias-sociales.md)

### Unidad temporal y cambio de régimen (C003)
Un período es una convención analítica: las fronteras cronológicas no son mecanismos. La resolución anual permite analizar fluctuaciones modernas; en la Antigüedad podrían existir intervalos centenarios. Mezclar resoluciones puede fabricar ciclos.
**Ejemplo simple:** Tres mediciones de población en 1200, 1250 y 1400 son irregulares; no representan tres años consecutivos.
[Clase](../curriculum/B01-fundamentos-y-epistemologia/C003-periodizacion-y-escalas-temporales.md)

### Causa necesaria, suficiente, alternativa (C004)
Una asociación es una regularidad; una explicación causal requiere un mecanismo, precedencia y descarte razonable de alternativas. Un factor puede elevar la probabilidad sin ser necesario ni suficiente. La selección retrospectiva de ejemplos favorece la confirmación.
**Ejemplo simple:** Un precio alto y protestas coinciden; una sequía puede afectar simultáneamente a ambos, sin que exista efecto directo estimado.
[Clase](../curriculum/B01-fundamentos-y-epistemologia/C004-causalidad-historica-y-mecanismos.md)

### Predicción ex ante y explicación ex post (C005)
Una hipótesis contrastable especifica observación que la debilitaría y población de aplicación. Explicar después de ver una crisis no equivale a anticiparla. Registrar predicciones antes de conocer los datos ayuda a evitar ajustes retrospectivos.
**Ejemplo simple:** La frase «habrá una crisis algún día» no permite evaluación porque carece de horizonte y variable objetivo.
[Clase](../curriculum/B01-fundamentos-y-epistemologia/C005-epistemologia-falsacion-y-prediccion.md)

### Agregación, sesgo y responsabilidad (C006)
Las sociedades no se reducen a índices. Evitar etiquetar individuos, etnias, pueblos o territorios como amenazas; usar datos agregados y contextualizar desigualdades. Incluir voces y fuentes locales, registrar incertidumbre y limitar el uso de modelos a investigación y prevención.
**Ejemplo simple:** Un promedio regional oculta diferencias de género y actividad laboral; su interpretación exige representatividad.
[Clase](../curriculum/B01-fundamentos-y-epistemologia/C006-etica-enfoque-humanista-y-pluralismo.md)

### Proveniencia y crítica de fuente (C007)
Una fuente primaria conserva evidencia directa del período; una secundaria la interpreta. Evaluar autoría, época, intención, cobertura y supervivencia documental. Los archivos no constituyen una muestra aleatoria del pasado.
**Ejemplo simple:** Un registro tributario excluye actores exentos; no equivale a un censo de población.
[Clase](../curriculum/B02-fuentes-historia-y-datos/C007-fuentes-primarias-y-secundarias.md)

### Polity, variable y codebook (C008)
Seshat reúne codificaciones cuantitativas sobre unidades políticas históricas. Importa conocer versión, alcance de cada indicador, intervalos y reglas de codificación. Desacuerdos entre expertos son información, no basura.
**Ejemplo simple:** Dos expertos codifican presencia institucional como sí y desconocido. No asignar automáticamente 1 y 0.
[Clase](../curriculum/B02-fuentes-historia-y-datos/C008-seshat-y-codificacion-historica.md)

### Clave compuesta y unidad de análisis (C009)
Un panel contiene observaciones de unidades repetidas en el tiempo. La clave sociedad-año debe ser única a la resolución elegida. Una sociedad puede cambiar fronteras; las unidades no siempre equivalen a estados actuales.
**Ejemplo simple:** La sociedad A tiene dos estimaciones de población en 1800 y una en 1810. Promediar sin conocer fuentes oculta divergencias.
[Clase](../curriculum/B02-fuentes-historia-y-datos/C009-paneles-sociedad-tiempo.md)

### MCAR, MAR, MNAR y desconocido (C010)
Un faltante no es cero. MCAR supone ausencia independiente de datos; MAR depende de variables observadas; MNAR puede depender del dato no observado. La imputación debe reflejar supuestos y no fingir certeza. El debate sobre creencias moralizantes ilustra consecuencias de recodificar faltantes.
**Ejemplo simple:** Cuatro registros: 1, 0, vacío, vacío. Proporción observada 1/2; si se asume todos los vacíos cero, 1/4.
[Clase](../curriculum/B02-fuentes-historia-y-datos/C010-valores-faltantes-y-certeza.md)

### Geometría, identificador y correspondencia (C011)
Los límites históricos varían y no encajan siempre en polígonos nacionales modernos. Guardar año de vigencia y geometría de referencia; evitar trasladar un dato a una región incompatible. Los mapas son representaciones parciales.
**Ejemplo simple:** Un distrito se divide en dos. Una suma antes y después solo es comparable si se reconstruye un perímetro común.
[Clase](../curriculum/B02-fuentes-historia-y-datos/C011-territorios-mapas-y-fronteras.md)

### Extracción, transformación, carga y metadatos (C012)
Una tubería reproducible conserva datos originales, valida tipos y claves, transforma en una capa separada y registra versión y checksum. Una licencia del código no concede permisos sobre datos de terceros.
**Ejemplo simple:** Un CSV cambia una columna de porcentaje a fracción: el validador debe detectar el rango o cambio de unidad.
[Clase](../curriculum/B02-fuentes-historia-y-datos/C012-etl-calidad-y-licencias.md)

### Stock, flujo y tasa (C013)
Un stock se mide en un instante; flujo durante un intervalo; tasa divide un cambio por una base y período. Distinguir porcentajes de puntos porcentuales. Una tasa anual no se debe sumar indiscriminadamente entre territorios.
**Ejemplo simple:** Desempleo pasa de 8 % a 10 %: +2 puntos porcentuales o +25 % relativo.
[Clase](../curriculum/B03-matematicas-para-sistemas-sociales/C013-magnitudes-tasas-y-unidades.md)

### Tasa continua y discreta (C014)
En crecimiento discreto P(t)=P0(1+r)^t con r por período y t número de períodos. En continuo P(t)=P0 exp(rt). Ambas versiones requieren r constante y no reflejan límites de recursos.
**Ejemplo simple:** 10000 habitantes al 2 % anual por 10 años dan 12189,94 en discreto.
[Clase](../curriculum/B03-matematicas-para-sistemas-sociales/C014-crecimiento-exponencial.md)

### Capacidad de carga y saturación (C015)
dP/dt=r P(1-P/K), con P stock, K capacidad de carga y r tasa temporal. Para 0<P<K hay crecimiento, pero se desacelera al aproximarse a K. K no es constante en sociedades reales: tecnología y comercio pueden modificarlo.
**Ejemplo simple:** P=500, K=1000, r=0,1/año: dP/dt=25 personas por año en ese instante.
[Clase](../curriculum/B03-matematicas-para-sistemas-sociales/C015-funciones-logisticas-y-limites.md)

### Escala min-max y signo (C016)
x'=(x-min)/(max-min) transforma valores en un rango de 0 a 1 si están dentro del intervalo. La escala depende de datos de referencia, debe ajustarse solo en entrenamiento y no elimina sesgos. Invertir el signo de variables protectoras requiere justificación.
**Ejemplo simple:** Si x=60, min=20, max=100, x'=0,5. Una nueva observación de 120 produce 1,25, no un error matemático.
[Clase](../curriculum/B03-matematicas-para-sistemas-sociales/C016-normalizacion-e-indices.md)

### Curva de Lorenz y Gini (C017)
Ordenar ingresos no negativos permite construir una curva acumulada. Gini=Σ_iΣ_j abs(x_i-x_j)/(2 n² μ), con μ media positiva. Mide concentración relativa, no nivel de pobreza. Ingresos negativos requieren otro tratamiento.
**Ejemplo simple:** Distribución 10,10,30: suma de diferencias ordenadas=80, n=3, media=50/3; Gini=80/300≈0,267.
[Clase](../curriculum/B03-matematicas-para-sistemas-sociales/C017-desigualdad-y-concentracion.md)

### Matriz de adyacencia y centralidad (C018)
Una matriz A registra aristas entre entidades; A_ij=1 indica vínculo en una red simple dirigida. El grado de salida cuenta enlaces salientes; centralidad no equivale necesariamente a poder. Definir si las aristas indican comercio, alianzas o información.
**Ejemplo simple:** A→B, A→C, B→C: grado saliente A=2, B=1, C=0.
[Clase](../curriculum/B03-matematicas-para-sistemas-sociales/C018-matrices-y-redes-sociales.md)

### Media, mediana y dispersión (C019)
La media usa todas las observaciones; la mediana resiste valores extremos. Desviación estándar expresa dispersión en unidades originales. En paneles, resumir por unidad y período evita combinar estructuras incompatibles.
**Ejemplo simple:** Ingresos 10,12,14,100: media 34, mediana 13. El valor extremo modifica la media.
[Clase](../curriculum/B04-estadistica-y-causalidad/C019-estadistica-descriptiva.md)

### Dependencia lineal y confusión (C020)
r=cov(X,Y)/(s_X s_Y), en [-1,1] cuando las varianzas son no nulas. El signo y magnitud describen asociación lineal; pueden surgir por tendencia común, selección o factores omitidos.
**Ejemplo simple:** X=1,2,3, Y=2,4,6 da r=1 pero el tiempo puede producir ambas tendencias.
[Clase](../curriculum/B04-estadistica-y-causalidad/C020-correlacion-y-covarianza.md)

### Coeficiente, intercepto y error (C021)
Modelo y=β0+β1x+ε. β1 indica cambio esperado en y por unidad x bajo especificación. Mínimos cuadrados minimiza suma de residuos al cuadrado; para inferencia se requieren supuestos y errores acordes con paneles.
**Ejemplo simple:** Con y=5+2x, en x=3 se predice 11. Si y observado=14, residuo=3.
[Clase](../curriculum/B04-estadistica-y-causalidad/C021-regresion-lineal-y-residuos.md)

### Incertidumbre muestral y de medición (C022)
Un intervalo de confianza frecuentista de 95 % alude a cobertura en repeticiones, no a probabilidad individual de parámetro fijo. Una fuente histórica puede tener error sistemático que el intervalo no captura.
**Ejemplo simple:** Estimación de media 50 con error estándar 3: intervalo normal aproximado 50 ±1,96*3.
[Clase](../curriculum/B04-estadistica-y-causalidad/C022-probabilidad-inferencia-e-intervalos.md)

### Heterogeneidad invariante (C023)
y_it=α_i+γ_t+βx_it+ε_it separa intercepto por sociedad y período común. Controla factores invariantes y shocks compartidos dentro del modelo, no cualquier confusor variable en el tiempo.
**Ejemplo simple:** A tiene mayor salario y estabilidad siempre; cambios dentro de A pueden ofrecer evidencia distinta a la comparación A-B.
[Clase](../curriculum/B04-estadistica-y-causalidad/C023-panel-y-efectos-fijos.md)

### Autocorrelación, rezago y corte (C024)
Valores próximos suelen depender entre sí. Una partición aleatoria hace que el futuro informe el pasado. Validar con ventanas expansivas, comparando contra persistencia y reportando error por sociedad.
**Ejemplo simple:** Entrenar 1980-2010, validar 2011-2015, probar 2016-2020; no normalizar usando todo el período.
[Clase](../curriculum/B04-estadistica-y-causalidad/C024-series-temporales-y-validacion.md)

### Balance poblacional (C025)
P_(t+1)=P_t+B-D+I-E. B nacimientos, D defunciones, I inmigración y E emigración son flujos del mismo intervalo. Censos incompletos y migración no registrada alteran el balance.
**Ejemplo simple:** P=100000, B=2000,D=1000,I=600,E=400 → 101200.
[Clase](../curriculum/B05-demografia-y-condiciones-materiales/C025-demografia-historica.md)

### Cohortes y dependencia demográfica (C026)
Una cohorte agrupa nacidos en intervalo; la razón de dependencia convencional divide personas 0-14 y 65+ por población 15-64. No mide directamente dependencia económica ni valor social.
**Ejemplo simple:** 20 mil menores, 10 mil mayores, 50 mil en edad activa: razón 60 por 100.
[Clase](../curriculum/B05-demografia-y-condiciones-materiales/C026-estructura-por-edades.md)

### Fracción urbana y redes (C027)
Urbanización U=P_urbana/P_total. Depende de migración, crecimiento natural y reclasificaciones administrativas. Comparar países exige definiciones compatibles.
**Ejemplo simple:** U crece de 60 % a 70 % mientras se incorporan comunas rurales al perímetro administrativo.
[Clase](../curriculum/B05-demografia-y-condiciones-materiales/C027-urbanizacion-y-movilidad.md)

### Exposición, vulnerabilidad y recuperación (C028)
Impactos demográficos dependen de condiciones previas, infraestructura e instituciones. La mortalidad por período puede examinarse con tasas ajustadas por edad; no atribuir cambios a una sola variable ni hacer inferencia clínica.
**Ejemplo simple:** Una población envejecida tiene tasa bruta de mortalidad mayor, aunque cada grupo de edad tenga menor tasa.
[Clase](../curriculum/B05-demografia-y-condiciones-materiales/C028-salud-epidemias-y-shocks.md)

### Participación, ocupación y desocupación (C029)
Desocupación=desocupados/fuerza de trabajo, no /población total. Participación=fuerza de trabajo/población en edad de trabajar. Cambios en informalidad, subempleo y salarios requieren mediciones propias.
**Ejemplo simple:** Trabajan 80, buscan trabajo 20, 100 no participan: desocupación 20 %, participación 50 %.
[Clase](../curriculum/B05-demografia-y-condiciones-materiales/C029-trabajo-capital-humano-y-empleo.md)

### Presión, resiliencia y restricción (C030)
Migración es respuesta a oportunidades, preferencias y restricciones; no es causa automática de inestabilidad. Examinar vivienda, servicios, políticas, empleo y derechos en contexto. Los datos agregados no permiten atribuir comportamientos a personas.
**Ejemplo simple:** Dos territorios reciben flujos similares; uno expande vivienda y servicios, otro no. Resultados pueden divergir.
[Clase](../curriculum/B05-demografia-y-condiciones-materiales/C030-migracion-recursos-y-adaptacion.md)

### PIB real por habitante (C031)
PIB real/habitantes mide producción promedio ajustada por precios dentro de una metodología. No representa ingreso disponible ni bienestar completo. Comparación histórica requiere precios y paridad de poder adquisitivo apropiados.
**Ejemplo simple:** PIB real sube 4 % y población 2 %: PIB por persona crece 1,04/1,02-1 ≈1,96 %.
[Clase](../curriculum/B06-economia-historica-y-fragilidad-fiscal/C031-pib-productividad-y-nivel-de-vida.md)

### Deflactor y poder de compra (C032)
Salario real W_r=W_n/(IPC/100) para índice IPC base 100. La inflación puede cambiar canastas y capacidad adquisitiva de hogares distintos. Evitar comparar series con bases diferentes sin empalme.
**Ejemplo simple:** Salario nominal=600 e IPC=120: real=500 en moneda base.
[Clase](../curriculum/B06-economia-historica-y-fragilidad-fiscal/C032-inflacion-y-salarios-reales.md)

### Umbral y transición (C033)
Una tasa de pobreza cuenta unidades bajo línea definida; Gini mide distribución. Movilidad requiere datos longitudinales o diseños específicos; no inferir movilidad individual a partir de cortes agregados.
**Ejemplo simple:** Cinco ingresos 2,4,6,8,10 con línea 5: 40 % bajo la línea.
[Clase](../curriculum/B06-economia-historica-y-fragilidad-fiscal/C033-pobreza-desigualdad-y-movilidad.md)

### Especialización y exposición (C034)
La exposición a un bien exportable depende de su peso y elasticidades; una caída de precio puede afectar recaudación, empleo y balanza externa. Diversificación puede amortiguar pero no garantiza estabilidad.
**Ejemplo simple:** Si 40 % de exportaciones es un bien y su precio cae 10 %, cantidad constante y demás precios iguales, exportaciones bajan 4 %.
[Clase](../curriculum/B06-economia-historica-y-fragilidad-fiscal/C034-produccion-recursos-y-comercio.md)

### Dinámica de deuda pública (C035)
d_(t+1)=((1+i)/(1+g))d_t-pb_t, con deuda/PIB d, interés nominal i, crecimiento nominal g y superávit primario pb como fracción del PIB siguiente; se omiten ajustes stock-flujo. No es recomendación financiera.
**Ejemplo simple:** d=0,50, i=0,06, g=0,04, pb=0,01 → d siguiente≈0,4996.
[Clase](../curriculum/B06-economia-historica-y-fragilidad-fiscal/C035-fragilidad-fiscal-y-deuda.md)

### Shock, tendencia y recuperación (C036)
Ciclo económico es fluctuación recurrente sin periodicidad fija. Una crisis puede tener causas externas, financieras, institucionales o productivas. La detección de ciclos depende del método y longitud de serie.
**Ejemplo simple:** Una caída de 10 % requiere subida de 11,11 % para volver al nivel original.
[Clase](../curriculum/B06-economia-historica-y-fragilidad-fiscal/C036-crisis-y-ciclos-economicos.md)

### Capacidad administrativa y autonomía (C037)
Capacidad estatal alude a implementación de decisiones, administración de recursos y provisión de bienes públicos. No equivale a tamaño del Estado ni a calidad democrática. Usar varios indicadores y documentos.
**Ejemplo simple:** Recaudación alta puede coexistir con servicios deficientes o baja confianza; no usar un indicador como sinónimo de todos los atributos.
[Clase](../curriculum/B07-instituciones-cohesion-y-poder/C037-estado-instituciones-y-capacidad.md)

### Constructos latentes y proxies (C038)
Confianza y legitimidad no se observan directamente; encuestas e indicadores de gobernanza son aproximaciones. Distinguir confianza interpersonal, institucional y apoyo a políticas particulares.
**Ejemplo simple:** Encuesta pregunta confianza en tribunales y parlamento. Son dimensiones distintas; promediar requiere justificación.
[Clase](../curriculum/B07-instituciones-cohesion-y-poder/C038-legitimidad-confianza-y-cohesion.md)

### Élite como categoría operacional (C039)
En teoría estructural-demográfica, las élites pueden incluir grupos con acceso a posiciones de influencia, riqueza o autoridad. Definir por contexto histórico; la educación superior no es sinónimo automático de élite. Evitar perfiles personales.
**Ejemplo simple:** Un sistema crea 300 aspirantes a 100 cargos en una categoría institucional hipotética.
[Clase](../curriculum/B07-instituciones-cohesion-y-poder/C039-elites-movilidad-y-competencia.md)

### Instituciones y medición comparada (C040)
V-Dem ofrece indicadores comparativos, muchos derivados de juicios de expertos y modelos de medición. Usar codebook, versiones e intervalos. No asumir que un índice captura toda la democracia ni que casos históricos son intercambiables.
**Ejemplo simple:** Dos estimaciones de un indicador son 0,60 y 0,63, con intervalos ampliamente superpuestos.
[Clase](../curriculum/B07-instituciones-cohesion-y-poder/C040-distribucion-de-poder-y-representacion.md)

### Eventos, estructura y contexto (C041)
Un registro de episodios colectivos requiere definiciones de inclusión y cobertura mediática. Las condiciones estructurales no implican un evento concreto. Investigar prevención, mediación, recuperación y resiliencia; no construir herramientas de vigilancia individual.
**Ejemplo simple:** Un archivo de prensa duplica referencias a un evento, mientras otro municipio tiene cobertura escasa.
[Clase](../curriculum/B07-instituciones-cohesion-y-poder/C041-conflicto-cooperacion-y-prevencion.md)

### Teoría de cambio y resultados (C042)
Una política debe ligar recursos, actividades, productos y resultados esperados, con supuestos e indicadores. Evaluar impactos requiere contrafactual creíble; monitoreo descriptivo no equivale a evaluación causal.
**Ejemplo simple:** Un programa de capacitación aumenta cobertura; el empleo regional sube simultáneamente por demanda externa.
[Clase](../curriculum/B07-instituciones-cohesion-y-poder/C042-politicas-publicas-y-evaluacion.md)

### Población, élites y Estado (C043)
Goldstone y desarrollos posteriores estudian cómo presión demográfica, competencia de grupos influyentes y capacidad estatal interactúan mediante retroalimentación. Se trata de una familia de modelos con operacionalizaciones distintas, no una ley universal de colapso.
**Ejemplo simple:** Una presión de empleo puede coexistir con ampliación de oportunidades y capacidad fiscal; la teoría propone estudiar su interacción.
[Clase](../curriculum/B08-teoria-estructural-demografica/C043-teoria-estructural-demografica.md)

### Operacionalización de malestar agregado (C044)
El bienestar material, juventud, urbanización y acceso a oportunidades se han considerado en operacionalizaciones de presión popular. Un proxy debe examinarse por período y cultura. Evitar confundir presión poblacional con conducta de una persona.
**Ejemplo simple:** La razón empleo/población baja mientras participación cae; una sola tasa de desocupación puede ocultar deterioro.
[Clase](../curriculum/B08-teoria-estructural-demografica/C044-potencial-de-movilizacion-popular.md)

### Oferta y demanda de posiciones (C045)
La idea de sobreproducción de élites se refiere a competencia creciente por posiciones escasas, pero el contenido depende de definición institucional, oportunidades y movilidad. El título profesional por sí solo no define pertenencia a una élite.
**Ejemplo simple:** Aspirantes hipotéticos pasan de 200 a 300, posiciones de 100 a 150: ambas razones son 2.
[Clase](../curriculum/B08-teoria-estructural-demografica/C045-sobreproduccion-de-elites.md)

### Recursos fiscales y legitimidad (C046)
El estrés estatal puede operacionalizarse con déficit, obligaciones, recursos y legitimidad. Las dimensiones no son intercambiables; deuda alta con capacidad fiscal fuerte puede ser diferente de deuda baja con baja recaudación.
**Ejemplo simple:** Dos estados hipotéticos tienen deuda/PIB 70 %, pero diferente vencimiento y acceso a recursos.
[Clase](../curriculum/B08-teoria-estructural-demografica/C046-estres-estatal.md)

### Construcción de puntuaciones (C047)
Como ejercicio separado de fórmulas canónicas, P=(M+E+F)/3 para componentes educativos en [0,1]. Versiones multiplicativas tienen respuesta distinta a un componente cercano a cero. Contrastar con resultados y baselines, sin presentar P como riesgo probabilístico.
**Ejemplo simple:** M=0,7 E=0,6 F=0,2: media=0,5; producto=0,084.
[Clase](../curriculum/B08-teoria-estructural-demografica/C047-indices-compuestos-y-sensibilidad.md)

### Falsabilidad y heterogeneidad (C048)
Las explicaciones alternativas incluyen shocks climáticos, instituciones, geopolítica y contingencia. Contrastar modelos con períodos no usados en calibración, probar definición de variables y documentar casos negativos.
**Ejemplo simple:** Un modelo describe tres casos escogidos tras conocer su resultado pero falla en dos casos comparables sin crisis.
[Clase](../curriculum/B08-teoria-estructural-demografica/C048-criticas-y-alternativas-teoricas.md)

### Stock, flujo y retroalimentación (C049)
En un sistema dinámico, un estado cambia por flujos y reglas. Un lazo reforzador amplifica cambios; uno compensador los atenúa. El signo de un lazo no es un juicio moral.
**Ejemplo simple:** Mayor recaudación financia capacidad administrativa, que puede mejorar recaudación: lazo reforzador hipotético.
[Clase](../curriculum/B09-dinamica-de-sistemas-y-simulacion/C049-dinamica-de-sistemas.md)

### Paso temporal y estabilidad numérica (C050)
Para dx/dt=f(x,t), Euler usa x_(n+1)=x_n+h f(x_n,t_n). Reducir h permite comprobar convergencia, aunque el método puede ser inestable. Mantener unidades de f en estado/tiempo.
**Ejemplo simple:** x=10, f=-0,2x, h=1 → 8 tras un paso; exacto 10e^-0,2≈8,187.
[Clase](../curriculum/B09-dinamica-de-sistemas-y-simulacion/C050-ecuaciones-diferenciales-y-euler.md)

### Puntos fijos y estabilidad (C051)
En un modelo de dos variables x'=a-bx+cy, y'=d-ex-fy, equilibrio resuelve ambas derivadas iguales a cero. Propiedades de estabilidad dependen de parámetros y no garantizan que el mundo alcance un punto fijo.
**Ejemplo simple:** Modelo x'=2-x, y'=1-y: punto fijo (2,1); pequeñas desviaciones decaen.
[Clase](../curriculum/B09-dinamica-de-sistemas-y-simulacion/C051-sistemas-acoplados-y-equilibrio.md)

### Sensibilidad a condiciones iniciales (C052)
Mapa logístico x_(t+1)=r x_t(1-x_t) para x en [0,1], r hasta 4. Puede exhibir equilibrio, ciclos y caos. No prueba que la historia sea caótica; sirve para estudiar límites de extrapolación.
**Ejemplo simple:** Con r=3, x0=0,2: x1=0,48, x2=0,7488.
[Clase](../curriculum/B09-dinamica-de-sistemas-y-simulacion/C052-no-linealidad-bifurcacion-y-caos.md)

### Propagación y cuantiles (C053)
Muestrear parámetros de distribuciones explícitas permite observar dispersión de resultados condicionada al modelo. Fijar semilla y repetir con otras. Intervalos simulados no son automáticamente confianza ni probabilidad real.
**Ejemplo simple:** Si un parámetro uniforme entre 0,1 y 0,3 es tasa, simular trayectorias con la misma población inicial.
[Clase](../curriculum/B09-dinamica-de-sistemas-y-simulacion/C053-monte-carlo-e-incertidumbre.md)

### Ajuste, equifinalidad y sensibilidad (C054)
Distintos valores de parámetros pueden producir curvas parecidas: equifinalidad. Minimizar un error no valida mecanismo ni identifica parámetros. Evaluar superficies de error y restricciones independientes.
**Ejemplo simple:** y=(a+b)t; observaciones perfectas revelan a+b=2, no cada parámetro.
[Clase](../curriculum/B09-dinamica-de-sistemas-y-simulacion/C054-calibracion-e-identificabilidad.md)

### Microreglas y emergencia (C055)
Un ABM representa agentes abstractos con estados, reglas de interacción y un entorno. Patrones agregados emergen de reglas; resultados dependen de supuestos. Calibrar con observaciones y verificar casos límite antes de interpretar.
**Ejemplo simple:** Agentes abstractos tienen recursos y pueden transferir una unidad a otro bajo una regla aleatoria. La distribución cambia aun conservando el total.
[Clase](../curriculum/B10-agentes-redes-e-inteligencia-artificial/C055-modelos-basados-en-agentes.md)

### Topología y contagio abstracto (C056)
Una red conecta nodos por relaciones definidas. Una dinámica de difusión permite explorar cómo cambia la adopción de una innovación bajo topologías distintas. No inferir la intención de individuos o diseñar manipulación social.
**Ejemplo simple:** Cadena A-B-C-D; con regla determinista de una arista por ronda, adopción desde A llega a D en 3 rondas.
[Clase](../curriculum/B10-agentes-redes-e-inteligencia-artificial/C056-redes-y-difusion.md)

### Dilemas y repetición (C057)
Un juego especifica jugadores, estrategias y pagos. Equilibrio de Nash es combinación sin mejora unilateral. Los pagos son hipótesis, no mediciones de utilidad real; instituciones y repetición cambian incentivos.
**Ejemplo simple:** Juego simétrico: CC=(3,3), CD=(0,4), DC=(4,0), DD=(1,1). D domina a C individualmente.
[Clase](../curriculum/B10-agentes-redes-e-inteligencia-artificial/C057-teoria-de-juegos-y-cooperacion.md)

### Predicción, fuga de datos y baseline (C058)
Aprendizaje automático explora relaciones no lineales, pero requiere datos suficientes, separación temporal y comparación con alternativas simples. Variables observadas después del resultado generan fuga.
**Ejemplo simple:** Usar el desempleo del año t+1 para anticipar y_(t+1) desde t evade el problema.
[Clase](../curriculum/B10-agentes-redes-e-inteligencia-artificial/C058-ciencia-de-datos-e-ia.md)

### NLP, extracción y recuperación (C059)
Indexar documentos por fragmentos conserva enlace a fuente, página y versión. Un modelo lingüístico puede ayudar a buscar hipótesis o entidades, no garantizar veracidad. Auditar extracción humana y no subir material restringido.
**Ejemplo simple:** Un modelo extrae «aumentó recaudación» de una cita que realmente dice «no aumentó».
[Clase](../curriculum/B10-agentes-redes-e-inteligencia-artificial/C059-procesamiento-de-textos-y-evidencia.md)

### Pruebas y registro de experimento (C060)
Una investigación computacional requiere entorno, versiones, semilla, código, datos permitidos y resultado regenerable. Las pruebas minúsculas detectan error matemático; integración revisa ejecución completa.
**Ejemplo simple:** Modificación de datos cambia una predicción. Un hash permite comprobar si corresponde a la misma versión.
[Clase](../curriculum/B10-agentes-redes-e-inteligencia-artificial/C060-reproducibilidad-software-y-auditoria.md)

### Complejidad social e instituciones (C061)
Comparar surgimiento de instituciones en distintos contextos exige periodización, demografía, ecología, arqueología y fuentes locales. No suponer evolución lineal de sociedades ni jerarquías culturales.
**Ejemplo simple:** Comparar Mesopotamia y sociedades del valle del Indo por organización urbana requiere considerar diferencias documentales.
[Clase](../curriculum/B11-historia-comparada-america-latina-y-chile/C061-civilizaciones-antiguas-y-surgimiento-estatal.md)

### Continuidad, fragmentación y transición (C062)
La desintegración de una institución no equivale a desaparición de población o cultura. Analizar cambios territoriales, fiscales, productivos y sociales; estudiar continuidad y recuperación, no solo colapso.
**Ejemplo simple:** Para el mundo romano tardío, una pregunta es qué instituciones persistieron en distintas regiones tras transiciones políticas.
[Clase](../curriculum/B11-historia-comparada-america-latina-y-chile/C062-imperios-transformaciones-y-resiliencia.md)

### Shocks, mercados y demografía (C063)
Cambios en población, tecnología y mercados pueden transformar relaciones laborales. Registros de salarios pueden representar oficios específicos o ciudades y no una economía completa.
**Ejemplo simple:** Una pregunta sobre la Europa posterior a epidemias históricas es cómo cambió el salario real entre regiones y ocupaciones.
[Clase](../curriculum/B11-historia-comparada-america-latina-y-chile/C063-sociedades-medievales-y-modernas-tempranas.md)

### Transición productiva y demográfica (C064)
Industrialización combina técnicas, energía, organización laboral, instituciones y mercados. Distintos países siguen trayectorias diferentes. Estudiar capacidad productiva, educación, salud y distribución conjuntamente.
**Ejemplo simple:** Comparar Reino Unido y otro país con Maddison exige ubicar cambios territoriales, unidades y estimaciones históricas.
[Clase](../curriculum/B11-historia-comparada-america-latina-y-chile/C064-industrializacion-y-mundo-contemporaneo.md)

### Dependencias, instituciones y ciclos (C065)
La región incluye sociedades heterogéneas. Especialización exportadora, deuda, instituciones y desigualdad son dimensiones investigables sin asumir destino común. CEPALSTAT facilita indicadores comparables con notas de definición.
**Ejemplo simple:** Comparar Chile, Perú y México por crecimiento y pobreza necesita ventanas y unidades armonizadas.
[Clase](../curriculum/B11-historia-comparada-america-latina-y-chile/C065-america-latina-desarrollo-y-fragilidad.md)

### Datos nacionales y cambios metodológicos (C066)
Chile ofrece fuentes de cuentas nacionales, IPC, empleo, población y datos sociales. Revisar empalmes, metodologías de encuestas y revisiones. Diseñar investigación agregada sobre empleo, salarios y capacidad fiscal, no perfilamiento ni alarmas.
**Ejemplo simple:** Estudiar cambios de empleo y salario real antes y después de un shock requiere considerar ajustes estacionales y cambios de encuesta.
[Clase](../curriculum/B11-historia-comparada-america-latina-y-chile/C066-chile-caso-longitudinal.md)

### Pregunta identificable y preregistro (C067)
Una revisión registra bases, términos, fechas, criterios y exclusiones. Un protocolo fija unidad, horizonte, hipótesis, variables, evaluación y manejo de faltantes antes de mirar el test. Las hipótesis exploratorias se etiquetan.
**Ejemplo simple:** Pregunta: ¿añaden indicadores económicos a la persistencia para pronosticar una variable agregada en un panel simulado?
[Clase](../curriculum/B12-investigacion-y-proyecto-integrador/C067-pregunta-revision-sistematica-y-protocolo.md)

### Contrato de datos y linaje (C068)
Un contrato documenta clave, tipos, unidad, validaciones y fuentes. Los datos sintéticos sirven para verificar software; no sirven como prueba empírica de hipótesis históricas.
**Ejemplo simple:** Panel ficticio con 6 unidades por 40 años, columnas de salarios, deuda y estrés latente simulado.
[Clase](../curriculum/B12-investigacion-y-proyecto-integrador/C068-diseno-y-construccion-del-dataset.md)

### Triangulación y benchmark (C069)
Contrastar una explicación estructural con persistencia, regresión sencilla y una hipótesis rival. Una métrica favorable no establece causalidad ni generalización. Evaluar cortes geográficos y temporales.
**Ejemplo simple:** Modelo A tiene MAE 0,12 y persistencia 0,10 en test; A es más complejo.
[Clase](../curriculum/B12-investigacion-y-proyecto-integrador/C069-proyecto-comparativo-y-modelos-rivales.md)

### Escenario condicional y pronóstico (C070)
Un escenario es una trayectoria bajo premisas, no declaración de lo que ocurrirá. Mostrar premisas, incertidumbre de parámetros y fuentes. Separar intervalos simulados de cobertura estadística calibrada.
**Ejemplo simple:** Escenarios de reducción, continuidad y aumento de presión material varían un parámetro de un sistema abstracto.
[Clase](../curriculum/B12-investigacion-y-proyecto-integrador/C070-escenarios-incertidumbre-y-comunicacion.md)

### Revisión de datos, resultados y retracciones (C071)
Replicar implica regenerar análisis con mismos insumos; reproducir evidencia en otros datos contrasta robustez. Investigar correcciones y retracciones. Un resultado no replicado es información y merece documentación.
**Ejemplo simple:** Debate Seshat sobre valores desconocidos y creencias moralizantes muestra cómo decisiones de codificación afectan inferencias.
[Clase](../curriculum/B12-investigacion-y-proyecto-integrador/C071-replicacion-critica-y-publicacion.md)

### Integración y defensa (C072)
Una investigación final combina una pregunta delimitada, fuentes trazables, modelo interpretable, benchmark, validación, análisis de incertidumbre, discusión histórica y ética. Publicar resultados nulos y alternativas.
**Ejemplo simple:** Evaluar un indicador de bienestar simulado o formular un estudio documental sobre Chile con datos autorizados.
[Clase](../curriculum/B12-investigacion-y-proyecto-integrador/C072-capstone-investigacion-cliodinamica.md)