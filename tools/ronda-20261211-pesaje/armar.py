import json, re, urllib.parse
B="https://rocaingenieria.com.ar"
HUB=f'<a href="{B}/producto/cintas-transportadoras/">cintas transportadoras</a>'
ART=f'<a href="{B}/producto/cinta-transportadora-en-artesa/">cinta en artesa</a>'
MANT=f'<a href="{B}/mantenimiento-industrial-integral/">mantenimiento industrial integral</a>'
def ul(i): return "<ul>\n"+"\n".join(f"<li>{x}</li>" for x in i)+"\n</ul>"
def faq(p): return "<h2>Preguntas frecuentes</h2>\n"+"\n".join(f"<h3>{q}</h3><p>{a}</p>" for q,a in p)
t="Hola, quiero cotizar: Balanza para cinta transportadora. Material: ___ Caudal: ___ Ancho de banda: ___ ¿Cinta nueva o existente?: ___"
WA=f'<p><a class="et_pb_button" href="https://wa.me/5491139016625?text={urllib.parse.quote(t)}">Cotizar por WhatsApp</a></p>'
P={"pesaje":dict(slug="balanza-para-cinta-transportadora-pesaje-continuo",
 title="Balanza para cinta transportadora (pesaje continuo)",
 ytitle="Balanza para cinta transportadora: pesaje continuo | Roca",
 ymeta="Sistema de pesaje continuo para cintas transportadoras nuevas o existentes: rodillos sobre celdas de carga, encoder y tablero con pantalla. Calibración en planta.",
 kw="balanza para cinta transportadora",
 excerpt="<p>Sistema de pesaje continuo para cintas transportadoras: rodillos instrumentados sobre celdas de carga, encoder de velocidad y tablero con pantalla táctil que muestra el caudal y el total acumulado. Se monta en cintas nuevas o existentes.</p>",
 content=f"""<p>La <strong>balanza para cinta transportadora</strong> (también llamada balanza de caudal másico o <strong>pesaje continuo</strong>) mide cuánto material pasa por la cinta sin detenerla. Diseñamos, fabricamos e instalamos el sistema completo, y lo montamos tanto en cintas nuevas como en <strong>cintas que ya están funcionando</strong>.</p>
<h2>Cómo funciona</h2>
<p>Uno o más rodillos de la cinta se reemplazan por <strong>rodillos instrumentados</strong> que apoyan sobre <strong>celdas de carga</strong>: todo el peso del material que pasa sobre ellos se transmite a las celdas. Un <strong>encoder</strong> mide la velocidad de la banda. Con el peso por metro y la velocidad, el sistema calcula el caudal instantáneo y lo va sumando para obtener el total.</p>
<h2>Qué incluye el sistema</h2>
{ul(["<strong>Kits de pesaje</strong>: rodillos instrumentados, soportes con celdas de carga y chapa corredera para ajustar la altura del rodillo respecto de la banda.","<strong>Encoder</strong> en gabinete protegido para medir la velocidad de la banda.","<strong>Cajas de unión y de acondicionamiento</strong> de señal, montadas sobre la estructura de la cinta.","<strong>Tablero con PLC y pantalla táctil</strong> para la cabina de control, con botones físicos de retención y reinicio del acumulado.","<strong>Manual</strong> de operación, instalación y mantenimiento."])}
<h2>Qué muestra la pantalla</h2>
{ul(["caudal instantáneo de material;","masa acumulada (totalizador) y un valor retenido con el botón de retención;","velocidad de la banda;","con dos rodillos pesadores por cinta, el promedio de ambos o cada uno por separado;","seguimiento de la tensión de la banda, a partir de la señal de las celdas."])}
<h2>Dónde se instala</h2>
<p>La estación de pesaje va en un <strong>tramo recto</strong> de la cinta, alejada del punto de carga, de las curvas y de la cabeza, donde el material ya viaja asentado. Los rodillos vecinos tienen que quedar alineados con los rodillos pesadores y la tensión de la banda tiene que ser estable. Lo definimos al ver la cinta.</p>
<h2>Tara y calibración</h2>
<p>Desde la pantalla se hace la tara con la cinta vacía y en marcha, y la calibración: se pasa una cantidad de material de peso conocido, se carga ese valor y el sistema corrige la ganancia. En la puesta en marcha calibramos primero en estático, con pesos patrón sobre los rodillos, y después en dinámico, con material pesado antes y después.</p>
<h2>Calibración y service de balanzas existentes</h2>
<p>También revisamos y calibramos <strong>balanzas de cinta ya instaladas, de otras marcas</strong>: revisión mecánica y electrónica, ajuste, calibración estática y dinámica e informe de calibración firmado por un ingeniero. Lo que surja de la revisión se cotiza aparte. Si necesitás que la calibración pase por el INTI, podemos iniciar el trámite (con un costo adicional). Es parte de nuestro servicio de {MANT}.</p>
<h2>Para qué sirve</h2>
{ul(["controlar la producción de una planta o de una línea;","controlar el caudal que va a una mezcladora, a un silo o a otra cinta (para regularlo, el PLC puede comandar el variador de la cinta o del alimentador);","controlar el stock que entra o sale de un acopio, silo o planta de clasificación;","detectar cuándo una cinta trabaja vacía o sobrecargada."])}
<p>Es un sistema para <strong>control de proceso y de producción</strong>. Si el peso se va a usar para vender o facturar, hace falta un instrumento con aprobación de modelo de metrología legal, que es otro trámite; consultanos.</p>
<h2>Qué necesitamos para cotizar</h2>
{ul(["qué material pasa y qué caudal aproximado;","ancho de banda y cómo es la estructura de la cinta (fotos o planos);","si la cinta es nueva o existente, y cuántas cintas hay que instrumentar;","dónde va el tablero y qué alimentación eléctrica hay."])}
<p>Si además necesitás la cinta, mirá la {ART} y el resto de las {HUB} que fabricamos.</p>
{WA}
{faq([("¿Se puede montar en una cinta que ya tengo?","Sí. El sistema está pensado para instalarse sobre la estructura de cintas existentes, reemplazando rodillos por rodillos instrumentados."),("¿Calibran balanzas de otras marcas?","Sí: revisión mecánica y electrónica, calibración estática y dinámica e informe firmado por un ingeniero."),("¿Qué precisión tiene?","Depende de la cinta, de cómo se instala la estación y de la calibración. Se verifica en la puesta en marcha pasando material de peso conocido."),("¿Entregan certificado de calibración?","Entregamos un informe con el protocolo de pesaje usado, firmado por un ingeniero. Si hace falta un certificado del INTI, iniciamos el trámite con un costo adicional.")])}""")}
json.dump(P,open("nueva.json","w"),ensure_ascii=False,indent=1)
print(len(re.sub("<[^>]+>"," ",P["pesaje"]["content"]).split()),"palabras")
