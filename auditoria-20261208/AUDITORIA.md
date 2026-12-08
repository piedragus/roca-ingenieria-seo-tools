# Auditoría rocaingenieria.com.ar, 2026-12-08

Auditoría de solo lectura: no se cambió nada en el servidor. En el servidor solo se escribieron `/tmp/roca-aud-dump.php` y `/tmp/roca-aud-20261208.json`, que se pueden borrar.

**Alcance:**
- **Crawl público:** 66 URLs del sitemap y 237 enlaces únicos, a un máximo de 2 pedidos por segundo.
- **Base de datos (lectura):** 68 productos (41 publicados), 21 categorías, 11 páginas y entradas, y 282 imágenes.
- **Search Console:** datos de Windsor de los últimos 28 días.
- **Velocidad:** Lighthouse 12.6 local, en celular. La API de PageSpeed dio "Quota exceeded".

No se repiten cosas que la bitácora ya da por resueltas: H1 únicos, metas, schema Product y FAQPage, enlaces 301, tipo E, CLS y llms.txt.

**Archivos:**
- `urls.csv`: datos por URL, más datos de Search Console.
- `productos.csv`: los 68 productos, en todos sus estados.
- `imagenes.csv`: las 282 imágenes, con marcas por problema.

## Lo que está bien (no tocar)

- **Las 66 URLs dan 200.** Hubo una excepción transitoria (ver P1-4).
- **Títulos y metas:** no hay títulos ni metas duplicados, todas las URLs tienen meta y el canonical es correcto en todas.
- **H1:** todas las URLs tienen uno solo.
- **Enlaces:**
  - 0 enlaces internos rotos;
  - 0 enlaces externos rotos;
  - 2 redirecciones externas sin importancia: Instagram y Facebook, que redirigen a su propia URL canónica.
- **Schema:**
  - LocalBusiness y BreadcrumbList en todas las URLs;
  - Product en las 41 fichas;
  - FAQPage en 21 URLs.
- **Lighthouse en celular, con caché:**

| Página | Rendimiento | SEO | LCP | CLS | Peso total |
|---|---|---|---|---|---|
| Home | 88 | 100 | 3,3 s | 0 | 570 KB |
| `/granalla-de-acero/` | 92 | 100 | 2,9 s | 0 | 469 KB |
| `/producto/granalladora-gancho/` | 93 | 100 | 3,0 s | 0 | 657 KB |
| `/categoria-producto/granalladoras/` | 90 | 100 | 3,5 s | 0 | 473 KB |

- **Formulario de contacto de la home y de Nosotros (Divi):**
  - envía por POST a la misma URL;
  - en el log de WP Mail Catcher, los "Nuevo mensaje de Roca Ingeniería" de noviembre salieron con status 1, o sea que el formulario funciona. No se envió nada.

---

## P1: impacto directo en ventas (hacer ya)

### P1-1. `/presupuesto/` (ID 25794) está roto: muestra el texto `[yith_ywraq_request_quote]`

- **Causa:** el plugin `yith-woocommerce-request-a-quote` está instalado pero **inactivo**, así que el shortcode se ve como texto plano.
- **Quién enlaza a esa página:**
  - las descripciones de las categorías 68 Turbina, 72 Mecanizados, 108, 69 y 71 (en Turbina y Mecanizados es el botón de contacto que se corrigió el 2026-12-07);
  - Nosotros (1610);
  - el producto 26723;
  - `llms.txt` ("Pedir presupuesto").
- **Arreglo recomendado (seguro):** reemplazar el contenido de 25794 por un bloque de cotización. No reactivar YITH.
  - Título: "Pedir presupuesto".
  - Texto: "Contanos qué necesitás (equipo, repuesto o granalla, medidas y cantidad) y te respondemos el mismo día hábil."
  - Botón grande a `https://wa.me/541139016625?text=Hola%2C%20quiero%20pedir%20un%20presupuesto.%20Producto%3A%20___%20Cantidad%3A%20___`.
  - El mismo `[et_pb_contact_form]` de la home, que ya funciona (copiar el módulo del layout de la home).
  - Email `contacto@rocaingenieria.com.ar` y dirección.
- **Después:**
  - sacar el `noindex` (deja de ser un carrito vacío) y meterla en el sitemap;
  - título Yoast: "Pedir presupuesto de granalladoras, repuestos y granalla | Roca".
- **Alternativa:** reactivar YITH. No la recomiendo, porque estaba desactivado por algo y obliga a revisar el carrito.

### P1-2. 16 fichas, 16 categorías y la home no tienen ningún botón de WhatsApp ni de cotización en el contenido

Hoy el único CTA en esas páginas es el globo flotante de Joinchat:
- aparece a los 3 s;
- el JS de WP Rocket está en "Delay JS" sin exclusiones.

No hay botón "Cotizar" ni precio. Tampoco hay ningún link `tel:` en todo el sitio.

- **Fichas sin botón:**

| ID | Ficha | Search Console (28 días) |
|---|---|---|
| 25756 | Turbina T4 | |
| 26542 | Carcasa filtrante | |
| 2573 | Tambor rotativo | |
| 26642 | Rueda de turbina | |
| 26647 | Protector de tapa | |
| 26615 | O-ring | |
| 26599 | Acople | |
| 26591 | Gatillo | |
| 26586 | Guantes | posición 3,1, 212 impresiones, 7 clics |
| 26895 | Goma 6 mm | |
| 26702 | Cartucho polvo y humo | |
| 26789 | Garnet | 75 impresiones |
| 2576 | Aspiradores CA | |
| 26723 | Aspiradores CL | |
| 26552 | Cuartos | |
| 26563 | Multibolsa | |

  La lista completa está en `productos.csv`, columna `wa_en_contenido=False`. La tumblast 26773 figura ahí por el 503 del crawl, pero sí tiene botón.
- **Arreglo, el de mayor efecto con una sola edición:** agregar a la **plantilla de producto de Divi (layout 25861)**, debajo del título o la galería, un botón fijo "Cotizar por WhatsApp".
  - El href lo arma un mu-plugin o shortcode: `https://wa.me/541139016625?text=Hola%2C%20quiero%20cotizar%3A%20{titulo del producto}.%20Cantidad%3A%20___`.
  - Al lado, un link `tel:+5491139016625` "Llamar".
  - Así quedan cubiertas las 41 fichas. En las que ya tienen botón en la descripción, el de la plantilla convive sin problema.
- **Categorías:** el mismo botón al final de la descripción. Se puede agregar desde `roca-seo-geo.php`, que ya imprime la descripción de categoría en el servidor.
- **Home:** botón en el héroe, ver P1-5.
- **Joinchat:** excluirlo de Delay JS (`rocket_delay_js_exclusions`: `joinchat`), para que el globo funcione sin esperar a que el usuario interactúe. Medir el CLS después.

### P1-3. Tres productos mandan el WhatsApp a OTRO número: +54 11 2539-2003

La post-meta `_joinchat` de cada uno sobrescribe el número global (+54 9 11 3901-6625):

| ID | Producto | Estado | Search Console |
|---|---|---|---|
| 26563 | `/producto/filtro-multibolsa/` | publicado | |
| 26615 | `/producto/oring-de-tolva/` | publicado | posición 4,3 |
| 26619 | manguera dual | borrador | |

- **Arreglo:** borrar la clave `telephone` de `_joinchat` en los 3 posts (o la meta entera) y purgar WP Rocket.
- **Preguntar a Agustín** de quién es ese número, por si hay más lugares (Google Business, folletos) que lo usan. En la base no aparece en ningún otro lado: ni en opciones, ni en términos, ni en contenidos.

### P1-4. La caché de WP Rocket se vacía cada 10 horas: las páginas frías tardan de 3 a 27 s y a veces dan 503

- En el crawl, unas 30 URLs con la caché fría tardaron de 3 a 27 s:
  - `/repuestos/` 24,8 s;
  - cangilón reforzado 26,9 s;
  - XAR450 22,5 s.
- La ficha tumblast dio **503** (y otra vez el 503 apareció en un pedido de prueba desde celular).
- Con la caché armada, la respuesta es de 0,03 a 0,4 s.
- **Configuración actual:** `purge_cron_interval=10` horas y precarga activada. La purga deja el sitio frío para el primer visitante y para Googlebot.
- **Arreglo (seguro):**
  - subir la vida de la caché a 7 días, o a 0 (sin purga por tiempo): el contenido cambia poco y WP Rocket ya purga al editar;
  - después de cada purga, correr `tools/calentar_cache.sh`.
  - **Opcional:** cron del hosting cada 6 h con `calentar_cache.sh`, en escritorio y celular (`cache_mobile=1`, pero `do_caching_mobile_files=0`).

### P1-5. La home no vende la granalla: H1 "Soluciones industriales" y ninguna mención a la granalla en el contenido

- **Situación:**
  - el título SEO dice "Granalla de acero y granalladoras…", pero el cuerpo de la home (1599) no nombra la granalla ni tiene precio ni CTA;
  - el texto es genérico ("Somos una empresa joven…");
  - la home recibe 326 impresiones y 21 clics, y es la página con más búsquedas de marca.
- **Arreglo (contenido, se puede aplicar sin datos nuevos):**
  - **H1:** "Granalladoras, repuestos y granalla de acero en Buenos Aires".
  - **Primer bloque, debajo del héroe:** "Granalla de acero esférica y angular en stock — USD 1,35/kg + IVA (USD 1,63 con IVA). Entrega en AMBA o por tu transporte. Consultá descuentos por volumen." Botones: [Cotizar granalla por WhatsApp] (mismo href que `/granalla-de-acero/`) y [Ver granulometrías] (a `/granalla-de-acero/`).
  - **"Los más buscados":** sumar cintas transportadoras, ciclones y guantes, las fichas con más clics en Search Console.
  - **Botones "Conocer más" (6):** cambiarlos por anchors descriptivos, por ejemplo "Ver granalladoras".

### P1-6. Dos direcciones distintas en la home

- El bloque de contacto de la home dice "Doctor Eizaguirre 737, San Justo" **y** "Mendoza 4053, San Justo".
- El schema LocalBusiness y llms.txt solo tienen Eizaguirre.
- **Necesita a Agustín:**
  - ¿Mendoza 4053 sigue vigente (planta u oficina)?
  - Si no, sacarla.
  - Si sí, ponerle una etiqueta ("Planta" / "Oficinas") y decidir cuál va en Google Business.
- **Horarios:** la home dice "Planta 8 a 13 y 14 a 17 · Oficinas 9 a 18", pero no qué días. Con los días (DATO A CONFIRMAR) se puede cargar `openingHours` en el schema.

---

## P2: mejoras de conversión y SEO con impacto medio

### P2-1. Fichas de repuestos finas, con menos de 150 palabras de descripción

Todas tienen tráfico de cola larga con buena posición en Search Console:

| ID | Ficha | Palabras | Search Console |
|---|---|---|---|
| 26895 | Goma 6 mm | 47 | posición 6 |
| 26615 | O-ring | 60 | posición 4,3 |
| 26647 | Protector de tapa | 70 | |
| 26601 | Válvula dosificadora | 81 | |
| 26591 | Gatillo dead man | 81 | posición 5,5, 2 clics |
| 26599 | Acople de boquilla | 99 | posición 6,5 |
| 26642 | Rueda de turbina | 101 | **posición 1,9** |
| 2573 | Tambor rotativo | 138 | 113 impresiones |
| 26586 | Guantes | 150 | **posición 3,1, 212 impresiones**; la consulta "guantes para arenadora" está en posición 3,3 |
| 26542 | Carcasa filtrante | 181 | |

- **Esquema para cada ficha**, igual al que ya se usó en rotor, codo y caja de control:
  - para qué sirve;
  - en qué equipo va (enlace a la ficha del equipo);
  - cuándo cambiarlo (síntomas de desgaste);
  - "qué necesitamos para cotizar" (modelo de equipo, medida, cantidad);
  - 3 preguntas frecuentes;
  - botón de WhatsApp con mensaje prellenado.
- **Datos que NO están en el sitio y hay que marcar como DATO A CONFIRMAR:**
  - medidas o diámetros del O-ring y del acople (rosca);
  - material del protector y de la rueda;
  - talles y largo de los guantes (el slug dice "latex": ¿confirmar el material?);
  - presentación de la goma (ancho y largo del rollo, dureza Shore);
  - vida útil.
- No inventar.

### P2-2. Tambor rotativo (2573) está "sin stock" en WooCommerce

- `_stock_status=outofstock`, por lo que `is_purchasable()=false`.
- Es un **equipo a pedido**, no un stock.
- No se ve en el frente, pero el schema Product y Merchant lo leen como no disponible.
- **Arreglo (seguro):** pasarlo a `instock`, como todos los demás.
- **Además:** la ficha tiene 138 palabras y no tiene botón. Hay que ampliarla con el esquema de gancho y estructuras: líneas económica y de producción (ya están en el texto) y "qué necesitamos" (tipo de pieza, peso por carga, producción). Capacidades y medidas: DATO A CONFIRMAR.

### P2-3. "Granalla" sigue entrando por la ficha esférica y no por la guía

| Consulta | Dónde entra | Posición | Impresiones | Clics |
|---|---|---|---|---|
| "granalla" | ficha esférica (25760) | 4,0 | 298 | 0 |
| "granalla de acero" | ficha angular | 19 | 127 | — |
| (total de la página) | `/granalla-de-acero/` | 8,8 | 182 | — |

- La ronda del 2026-12-07 ya ajustó títulos y metas. Medir antes de seguir.
- **Si en 3 semanas sigue igual:**
  - en las fichas, un enlace arriba, en el primer párrafo, a `/granalla-de-acero/` con anchor "granalla de acero";
  - en la guía, un bloque "Comprar" visible arriba con las dos fichas.
- **Schema:** `/granalla-de-acero/` no tiene FAQPage, aunque tiene una sección "Preguntas frecuentes". Revisar por qué `roca-seo-geo.php` no la detecta (¿el encabezado está en otro módulo o con otro texto?).

### P2-4. Categorías: vacías, sin texto o con la misma intención

- **Vacías (0 productos):**
  - **115 "Accesorios de neumática":** tiene 53 palabras de descripción. Asignarle gatillo, acople y válvula, o esconderla como la "62" (noindex y fuera de `get_terms`).
  - **112 "Repuestos para filtración de líquidos":** los 8 cartuchos están en borrador. Igual que la 115: esconderla o publicar cartuchos.
  - **107 "62":** ya está oculta. Borrarla cuando Agustín lo decida.
- **73 "Sistema de movimiento de materiales":**
  - descripción vacía en la base y 1 solo producto (cintas);
  - compite con la ficha de cintas (2.489 impresiones) y con la 113.
  - **Arreglo:** escribir una descripción de 150 a 250 palabras que haga de hub (cintas, norias y cangilones, sinfines, enlaces a la 113) o fusionarla con la 113. **No** escribir otra página "cintas" que canibalice la ficha.
- **105 "Granalla":** tiene canonical a la guía y está bien. No tocar.
- **70 "Repuestos":** la categoría madre tiene 23 productos, solo 86 palabras de descripción, 77 impresiones y 5 clics. Ampliarla con una tabla "repuesto → equipo → link".
- **H1 débiles en categorías:** "Nuestros productos: Manga / Turbina / Cartucho / Fundidos". En `roca-h1.php`, usar como H1 un nombre descriptivo:

| Categoría | H1 propuesto |
|---|---|
| Manga | "Filtros de mangas y mangas filtrantes" |
| Turbina | "Granalladoras por turbina" |
| Cartucho | "Aspiradores de cartuchos" |
| Fundidos | "Repuestos fundidos para granalladoras" |
| Mecanizados | "Mecanizados a medida" |
| Aire comprimido | "Granalladoras por aire comprimido" |

  Arreglo seguro.

### P2-5. Cintas transportadoras (26546): 2.489 impresiones, CTR 0,9 %, posición 11

- La reescritura del 2026-12-07 tiene apenas 1 día: medir antes de volver a tocarla.
- **Lo que falta, según las consultas:**

| Consulta | Impresiones | Posición |
|---|---|---|
| "cinta transportadora de rodillos" | 27 | 48 |
| "de cadena" | 22 | 46 |
| "bandas transportadoras" | 51 | 32 |
| "proveedores / fabricantes de cintas" | 62 / 46 | 15 / 17 |
| "precio" | 23 | 9 |

- **Propuesta:**
  - una sección "¿Fabricamos cintas de rodillos / de cadena / de malla?", que responda sí o no (DATO A CONFIRMAR qué tipos fabrica Roca);
  - un "Fabricantes de cintas transportadoras en Buenos Aires" en el H2 de presentación;
  - "Precio: según largo, ancho y material — cotizá por WhatsApp", sin cifras.
- **Ojo:** el texto de la descripción corta tiene solo 6 palabras.

### P2-6. Mantenimiento industrial (26051)

- **Situación:**
  - H1 "Servicio técnico";
  - título "Mantenimiento Industrial Integral - Roca Ingeniería";
  - la consulta "empresas de mantenimiento industrial" está en posición 9,6 con 30 impresiones y 0 clics;
  - sin botón de WhatsApp;
  - 506 palabras.
- **Arreglo:**
  - H1: "Mantenimiento industrial y servicio técnico de granalladoras";
  - título: "Mantenimiento industrial en Buenos Aires: granalladoras, aspiración y transporte | Roca";
  - agregar botón de WhatsApp;
  - agregar sección "Qué equipos atendemos" (de marca propia y de otras marcas: DATO A CONFIRMAR) y "Zona de servicio" (AMBA: DATO A CONFIRMAR si se viaja al interior).
- **Fotos:** 10 sin alt. Sus fotos son de 2023.

### P2-7. Políticas de calidad (26045): 34 palabras en la base, ~101 en la página; la política es una IMAGEN

- La política es un JPG con el logo y la firma: `PC_Nuestra-Politica-de-Calidad-nuevo-logo-Roca-scaled-1.jpg`.
- **Arreglo (seguro):** pasarla a texto HTML, transcrita literal de la imagen, sin la firma:

> **Política de Calidad.** La Dirección de Roca Ingeniería asume la responsabilidad de mantener un Sistema de Gestión de Calidad relacionado con el "Desarrollo, Producción, Postventa, Implementaciones, Servicios y Comercialización de maquinaria y repuestos de equipos productivos para la Industria Latinoamericana", y se compromete a proporcionar los recursos necesarios para:
> - La mejora continua del Sistema de Gestión de Calidad.
> - Asegurar la satisfacción de los clientes y de las partes interesadas, contemplando sus requisitos y afianzando la relación.
> - Establecer relaciones sólidas con nuestros proveedores.
> - Asegurar el compromiso del cumplimiento de los requisitos legales aplicables, como el uso de los estándares internacionales en materia de informática y otros requisitos a los que suscriba.
> - Establecer un marco de referencia para los objetivos de calidad.
> - Asegurar la confidencialidad de los datos de nuestros clientes.
> - Velar permanentemente por la protección y seguridad de los empleados durante el desarrollo de sus actividades, brindándoles los recursos necesarios, manteniendo un ambiente de trabajo confortable, motivando el compromiso de nuestro personal y brindándoles capacitación de excelencia.
>
> Dirección — 18 de octubre de 2022. Esta política se comunica a todas las partes interesadas.

- **Sumar** un párrafo "Cómo controlamos la calidad en taller" (inspección, pruebas en planta, garantía): DATO A CONFIRMAR, no inventar.
- **Imagen:** dejarla como descarga o sacarla. Hoy no tiene alt.

### P2-8. Borradores a publicar

| ID | Qué es | Qué falta |
|---|---|---|
| **26990** | Granalladora de tubos (exterior e interior), 596 palabras, **sin imagen** | Llms.txt ya nombra el tipo "tubos", pero no hay página. Faltan fotos sin logo viejo y sin cliente. Necesita fotos de Agustín. |
| 26869 | Sinfín transportador a medida | Sin imagen. Publicar con un render o diagrama "cómo medir". |
| 26871 | Sinfín transportador | Sin imagen. Igual que 26869. |
| 26870 | Criba rotativa | Sin imagen. Igual que 26869. |
| 26872 | Criba rotativa | Sin imagen. Igual que 26869. |
| 26985 y 26986 | Notas sobre granalla | Listas desde el 2026-11-24, con el "Consultá descuentos por volumen" que hay que sacar según la ronda del 2026-12-07. Revisar y publicar: son los que mejor atacan "tipos de granalla" (24 impresiones, posición 8,7). |
| Cinta y rodillos (11 IDs) | Repuestos | Ver `productos.csv`. Siguen pendientes por datos técnicos (bitácora del 2026-12-07). |
| Kit de tolvas 26651 | Repuesto | Igual que cinta y rodillos. |
| Manguera dual 26619 | Repuesto | Igual que cinta y rodillos. Además tiene el WhatsApp con el número distinto (P1-3). |
| 8 cartuchos de líquidos | Repuestos | Igual que cinta y rodillos. |

- Al publicar 26869 a 26872, sacarlos de la categoría 73 y pasarlos a la 113.

### P2-9. Imágenes pesadas en fichas con tráfico

11 imágenes de más de 300 KB están en productos publicados:

| ID | Imagen | Peso | Formato y tamaño | Ficha |
|---|---|---|---|---|
| 26716 | `GRANALLA_ANGULAR_G18.png` | 717 KB | PNG | angular |
| 26743 | `maquina-de-granallado-con-grua-incorporada-scaled.jpg` | 585 KB | | estructuras |
| 26749 | `funcionamiento-filtro-multibolsa` | 500 KB | PNG | |
| 26728 a 26731 | 4 fotos de `ASPIRADOR_CARTUCHOS_VERTICALES` | 307 a 476 KB | 2160×2880 | |
| 26774 | `Granalladora-de-cinta-rotativa.png` | 444 KB | | tumblast |
| 26785 | `IMG_5099-scaled.jpg` | 423 KB | | estructuras |
| 26720 | `ASPIRADOR-CARTUCHOS-CA.png` | 352 KB | | |
| 26779 | Esquema de la ganchera | 350 KB | PNG | |

- Imagify sirve AVIF/WebP en 272 de las 282, así que el efecto real es menor. Aun así:
  - pasar las fotos en PNG a JPG o WebP;
  - limitar el tamaño a 1600 px.
- **Sin WebP ni AVIF (10):** las 5 renders del 2026-12-07 (26974 a 26978), `goma.jpg` 26894, 26483, 26472, 26212 y 26034. Correr "Optimizar" en Imagify para esos IDs.
- **114 imágenes sin alt en la biblioteca.** En el HTML el carrusel ya pone alt automático. Lo que de verdad falta está en:
  - Nosotros (18 imágenes);
  - Mantenimiento (10);
  - Repuestos (8);
  - Políticas (4).

  Son imágenes de Divi de 2023: `nosotros-2.jpg`, `Granalladoras-Roca-1.jpg`, `Servicio-tecnico-1.jpg`, íconos `Roca-Ingenieria-*-icon.png` y otras. A los íconos decorativos ponerles `alt=""`; a las fotos, un alt descriptivo.

---

## P3: prolijidad y riesgo bajo

1. **Fotos con posible logo viejo:** 40 de las 41 fichas publicadas tienen todas sus fotos anteriores a 2026-11.
   - Solo la mesa rotativa (26989) tiene fotos editadas en diciembre: ningún otro archivo de `uploads` fue modificado después del 2026-11-01.
   - La lista está en `imagenes.csv`, marca `SOSPECHA logo viejo`. Las 9 marcadas "(baja)" son renders o diagramas.
   - **Prioridad de revisión visual** (por tráfico en Search Console):
     1. cintas 26546;
     2. granalla esférica 25760 y angular 26714;
     3. ciclones 26567;
     4. estructuras 26782;
     5. gancho 25752;
     6. guantes 26586;
     7. filtros de mangas 26471;
     8. tumblast 26773;
     9. tambor 2573.
   - **Necesita una persona** que mire las fotos.
2. **Archivo con nombre de empresa o evento:** `wp-content/uploads/2025/06/prolec-para-fimaqh-scaled.jpg` (ID 26659).
   - No está adjunto a nada ni usado en el contenido, pero es público.
   - El nombre podría identificar a un cliente: borrarlo de la biblioteca, o renombrar el archivo, si Agustín confirma.
3. **Borradores basura (tirar a la papelera):**
   - 26979 "This is the post title" (entrada);
   - 26706 "SAPITOS (Copy)" (producto, 4 palabras).
4. **H1 de la ficha tumblast (26773):** "Granalladora de Cinta Rotativa Industrial (Tumblast) LINEA CG", mientras que el título SEO dice "cinta de goma". Cambiar el título del producto a "Granalladora de cinta de goma (tumblast) línea CG" sin tocar el slug.
5. **Alt engañoso en el carrusel global:** "Roca Ingenieria Abrasivos granalla de acero **inoxidable** esferica". Si no se vende granalla inoxidable, corregirlo a "Granalla de acero esférica".
6. **Títulos sin rehacer** que todavía llevan "- Roca Ingeniería" largo o capitalización inglesa: rueda, protector, acople, válvula, gatillo, guantes, goma, garnet, mantenimiento. Unificar al formato "X | Roca". Va junto con P2-1.
7. **Distribuidores en la home** (SMI México y Caser Chile, con emails de contacto): no son clientes, pueden quedar.
   - Los enlaces externos no tienen `rel` y salen en todas las páginas del pie (65 páginas también enlazan a lineamagna y armadurasroca). No hace falta cambiar nada.
   - Confirmar con Agustín que los dos distribuidores siguen vigentes.
8. **Formulario de reclamos en Google Forms:** está bien y funciona. Opcional: agregar el WhatsApp como canal.
9. **Merchant:** el feed sigue en 2 ítems, sin cambios. No se auditó la cuenta.

---

## Fuera de alcance o sin datos
- **PageSpeed API:** dio "Quota exceeded". Se midió con Lighthouse local y TTFB con curl.
- **Search Console:** datos de los últimos 28 días desde Windsor, en `urls.csv` y `productos.csv`. Las consultas usadas están resumidas en P2-3 y P2-5.
