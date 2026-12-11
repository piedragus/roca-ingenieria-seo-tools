import json, urllib.parse
B="https://rocaingenieria.com.ar"
HUB=f'<a href="{B}/producto/cintas-transportadoras/">cintas transportadoras</a>'
CAT=f'<a href="{B}/categoria-producto/sistema-de-movimiento-de-materiales/">sistemas de movimiento de materiales</a>'
MANT=f'<a href="{B}/mantenimiento-industrial-integral/">mantenimiento industrial integral</a>'
ROD=f'<a href="{B}/producto/rodillo-de-acero-cinta-transportadora/">rodillos de acero</a>'
def wa(prod, campos):
    t=f"Hola, quiero cotizar: {prod}. "+" ".join(f"{c}: ___" for c in campos)
    return f'<p><a class="et_pb_button" href="https://wa.me/5491139016625?text={urllib.parse.quote(t)}">Cotizar por WhatsApp</a></p>'
def faq(pares): return "<h2>Preguntas frecuentes</h2>\n"+"\n".join(f"<h3>{q}</h3><p>{a}</p>" for q,a in pares)
def ul(items): return "<ul>\n"+"\n".join(f"<li>{i}</li>" for i in items)+"\n</ul>"
ENTREGA="Entregamos en AMBA o despachamos por el transporte que indique el cliente. La instalación se coordina en cada caso."
P={}

P["plana"]=dict(slug="cinta-transportadora-plana-banda-goma", title="Cinta transportadora plana de banda de goma",
 ytitle="Cinta transportadora plana para piezas y cajas | Roca",
 ymeta="Cinta transportadora plana para piezas, cajas y bultos: banda de goma, rolo motriz y rolo de cola, fabricada a medida. Cotizá por WhatsApp.",
 kw="cinta transportadora plana para piezas",
 excerpt="<p>Cinta transportadora plana para piezas, cajas y bultos, con banda de goma, rolo motriz y rolo de cola, fabricada a medida en nuestro taller para mover piezas, cajas o material en tramos horizontales o con poca pendiente.</p>",
 content=f"""<p>La <strong>cinta transportadora plana</strong> es la de construcción más simple: una banda de goma que corre sobre una cama o sobre rodillos, tirada por un <strong>rolo motriz</strong> en un extremo y tensada por un <strong>rolo de cola</strong> (tensor) en el otro. Es la cinta para mover <strong>piezas, cajas y bultos</strong>. En Roca Ingeniería la fabricamos a medida para tu planta: largo, ancho, altura de trabajo y velocidad salen del proceso, no de un catálogo.</p>
<h2>Cuándo conviene una cinta plana</h2>
{ul(["Tramos horizontales o con poca pendiente.","Piezas, cajas, bolsas o bultos que tienen que avanzar de un puesto a otro.","Alimentación y salida de máquinas, líneas de armado, de inspección o de clasificación.","Material suelto en cantidades moderadas, cuando no hace falta formar artesa."])}
<p>Si el material es a granel y en mucho volumen, conviene la <a href="{B}/producto/cinta-transportadora-en-artesa/">cinta en artesa</a>; si tiene que subir con pendiente fuerte, la <a href="{B}/producto/cinta-transportadora-con-tacos-chevron/">cinta con tacos o chevron</a>.</p>
<h2>Cinta transportadora para piezas y cajas: cómo la fabricamos</h2>
{ul(["<strong>Estructura</strong> de acero, fija o sobre ruedas, a la altura de trabajo que necesites.","<strong>Banda de goma</strong> del ancho y el tipo adecuados al producto (lisa, con laterales de contención si hace falta).","<strong>Rolo motriz</strong> con motorreductor y <strong>rolo de cola</strong> con tensor para ajustar la banda.",f"<strong>Cama de apoyo</strong> o {ROD} de carga y de retorno, según el peso de lo que se transporta.","Opcionales: velocidad variable, laterales de contención, raspador de banda."])}
<h2>Repuestos y service</h2>
<p>Los rolos y rodillos los fabricamos nosotros, y la banda la conseguimos en el país, también para cintas de otras marcas. Si tu cinta ya está instalada, la revisamos con nuestro servicio de {MANT}.</p>
<h2>Qué necesitamos para cotizar</h2>
{ul(["qué se transporta (piezas, cajas, material suelto) y su peso o caudal;","largo, ancho disponible y altura de trabajo;","si es fija o móvil y cómo se carga y descarga;","si necesita velocidad variable, laterales o algún accesorio."])}
<p>Con un croquis o fotos del lugar te pasamos la propuesta. También podés ver el resto de las {HUB} que fabricamos.</p>
<p>Entregamos en AMBA o despachamos por el transporte que nos indiques.</p>
{wa("Cinta transportadora plana",["Producto","Largo","Ancho","Altura"])}
{faq([("¿Se puede hacer móvil?","Sí, sobre ruedas, para cambiarla de puesto o usarla en carga y descarga."),("¿Puede tener pendiente?","Sí, mientras el producto no resbale sobre la banda. Para pendientes mayores se usa banda con tacos o chevron."),("¿Hacen repuestos para cintas de otras marcas?","Sí: rolos y rodillos según la pieza original o tus medidas, y te conseguimos la banda.")])}""")

P["artesa"]=dict(slug="cinta-transportadora-en-artesa", title="Cinta transportadora en artesa para materiales a granel",
 ytitle="Cinta transportadora en artesa para granel a medida | Roca",
 ymeta="Cinta transportadora en artesa con estaciones trío de rodillos para arena, áridos, granos, granalla y otros materiales a granel. Cotizá por WhatsApp.",
 kw="cinta transportadora en artesa",
 excerpt="<p>Cinta transportadora en artesa, con estaciones de rodillos dúo o trío que dan forma de canal a la banda, para mover materiales a granel. Fabricada a medida del material y del caudal.</p>",
 content=f"""<p>La <strong>cinta transportadora en artesa</strong> lleva la banda apoyada sobre <strong>estaciones de rodillos en trío</strong> (o dúo en bandas angostas), que la doblan en forma de canal. Así entra más material por metro de banda y el material no se derrama por los costados. Es la cinta indicada para <strong>materiales a granel</strong>: arena, áridos, tierra, granos, chips, granalla, escoria o material de reciclado.</p>
<h2>Cuándo conviene la artesa</h2>
{ul(["Material suelto en volumen, donde una cinta plana derramaría por los bordes.","Caudales altos y tramos largos.","Carga desde tolva, pala o descarga de otra máquina."])}
<p>Para piezas o bultos es mejor la <a href="{B}/producto/cinta-transportadora-plana-banda-goma/">cinta plana</a>. Si el granel tiene que subir con pendiente fuerte, se usa banda con <a href="{B}/producto/cinta-transportadora-con-tacos-chevron/">tacos o chevron</a>, y si tiene que subir en vertical, un <a href="{B}/producto/elevador-de-cangilones-noria/">elevador de cangilones</a>.</p>
<h2>Cómo la fabricamos</h2>
{ul(["<strong>Estaciones de carga</strong> en trío (o dúo en bandas angostas), según el ancho de banda y el material.",f"<strong>Rodillos de retorno</strong> y {ROD} para las estaciones.","<strong>Rolo motriz</strong> con motorreductor y rolo de cola con tensor.","<strong>Tolva de carga</strong> y faldones de goma para que el material caiga centrado y no se escape.","<strong>Raspador</strong> en la descarga para que el material pegajoso no vuelva por el retorno.","Opcionales: cobertores y estructura móvil. Otros accesorios se estudian en cada caso."])}
<h2>Qué tiene en cuenta el diseño</h2>
<p>El ancho de banda, el ángulo de las estaciones y la velocidad salen del material (densidad, tamaño, si es abrasivo, húmedo o pegajoso) y del caudal que tiene que mover. Por eso cada cinta en artesa se calcula para tu proceso.</p>
<h2>Qué necesitamos para cotizar</h2>
{ul(["qué material es y cómo es (abrasivo, húmedo, pegajoso o caliente: la banda de goma tiene un límite de temperatura y, si se supera, evaluamos otra solución);","caudal en toneladas por hora;","largo total y desnivel entre carga y descarga;","cómo se carga y dónde descarga."])}
<p>También podés ver el resto de las {HUB} y los {CAT}.</p>
<p>La entregamos en AMBA o la despachamos por tu transporte, y coordinamos la instalación en planta.</p>
{wa("Cinta transportadora en artesa",["Material","Caudal","Largo","Desnivel"])}
{faq([("¿Por qué trío y no plana?","Las tres rodillos inclinados forman el canal: entra más material por metro de banda y no se derrama. En bandas angostas a veces alcanza con dos (dúo)."),("¿Sirve para material abrasivo como granalla o arena?","Sí; se eligen banda, rodillos y protecciones para ese desgaste."),("¿La instalan?","Sí, coordinamos la instalación y la puesta en marcha en planta.")])}""")

P["chevron"]=dict(slug="cinta-transportadora-con-tacos-chevron", title="Cinta transportadora con tacos o chevron para pendientes",
 ytitle="Cinta transportadora con tacos o chevron (inclinada) | Roca",
 ymeta="Cinta transportadora inclinada con banda de tacos o nervios chevron para subir material con más pendiente sin que se deslice. Fabricada a medida.",
 kw="cinta transportadora con tacos",
 excerpt="<p>Cinta transportadora inclinada con banda de tacos o nervios chevron, para subir material con más pendiente que una banda lisa sin que se deslice hacia atrás. Fabricada a medida.</p>",
 content=f"""<p>Una banda lisa solo puede subir hasta el ángulo en que el material empieza a resbalar. La <strong>cinta transportadora con tacos o chevron</strong> resuelve eso: la banda lleva nervios en V (chevron) o tacos transversales que retienen el material y permiten <strong>subir con más pendiente</strong> en menos largo de cinta.</p>
<h2>Chevron o tacos: cuál conviene</h2>
{ul(["<strong>Banda chevron</strong> (nervios en V): para granel suelto como arena, áridos, granos o chips, en pendientes moderadas. Se limpia bien con raspador.","<strong>Banda con tacos</strong> transversales, y laterales si hace falta: para pendientes más fuertes o para piezas y material que tiende a rodar."])}
<p>La pendiente máxima depende del material y del tipo de banda; la definimos en el diseño. Si hay que subir en vertical, la solución es un <a href="{B}/producto/elevador-de-cangilones-noria/">elevador de cangilones (noria)</a>.</p>
<h2>Cómo la fabricamos</h2>
{ul(["Estructura inclinada, fija o móvil, con el ángulo que pide tu planta.","Banda chevron o con tacos del ancho adecuado al caudal.","Rolo motriz con motorreductor y rolo de cola con tensor.",f"{ROD.capitalize()} y estaciones de carga y de retorno.","Tolva de carga y faldones; laterales de contención si el material lo pide."])}
<h2>Usos habituales</h2>
{ul(["Llenado de tolvas, silos y mezcladoras.","Carga de camiones o contenedores.","Pasar material de un nivel a otro dentro de la planta.","Alimentación de zarandas, trituradoras y mezcladoras."])}
<h2>Qué necesitamos para cotizar</h2>
{ul(["material y caudal;","altura que hay que subir y largo disponible en planta;","cómo se carga y dónde descarga;","si es fija o móvil."])}
<p>Mirá también la <a href="{B}/producto/cinta-transportadora-en-artesa/">cinta en artesa</a>, la <a href="{B}/producto/cinta-transportadora-plana-banda-goma/">cinta plana</a> y el resto de las {HUB}.</p>
<p>Se entrega en AMBA o por el transporte del cliente; el montaje se coordina en cada caso.</p>
{wa("Cinta transportadora con tacos o chevron",["Material","Caudal","Altura a subir","Largo disponible"])}
{faq([("¿Cuánta pendiente puede subir?","Depende del material y del tipo de banda. Con chevron o tacos se sube bastante más que con banda lisa; el ángulo exacto se define en el diseño."),("¿Se limpia bien la banda chevron?","Sí, con un raspador adecuado al perfil de la banda en la descarga."),("¿Puede ser móvil?","Sí, sobre ruedas. La altura de descarga regulable se estudia según el caso.")])}""")

P["rodillos"]=dict(slug="transportador-de-rodillos", title="Transportador de rodillos por gravedad o motorizado",
 ytitle="Transportador de rodillos por gravedad o motorizado | Roca",
 ymeta="Camino de rodillos motorizado o por gravedad para perfiles, vigas, caños y chapas, y también cajas y pallets. Fabricado a medida en Argentina.",
 kw="transportador de rodillos",
 excerpt="<p>Camino de rodillos por gravedad o motorizado para piezas pesadas —perfiles, vigas, caños y chapas— y también cajas o pallets. Fabricado a medida.</p>",
 content=f"""<p>El <strong>transportador de rodillos</strong> (o camino de rodillos) mueve cargas con base firme apoyadas directamente sobre rodillos: <strong>piezas pesadas como perfiles, vigas, caños y chapas</strong>, y también cajas, bandejas o pallets. No lleva banda: la carga rueda sobre ellos. Lo fabricamos <strong>por gravedad</strong> o <strong>motorizado</strong>, a medida de lo que se transporta y del lugar.</p>
<h2>Por gravedad o motorizado</h2>
{ul(["<strong>Por gravedad:</strong> los rodillos giran libres y la carga avanza empujada a mano o por una leve pendiente. Es simple, no consume energía y casi no tiene mantenimiento. Ideal para puestos de armado, empaque y depósito.","<strong>Motorizado:</strong> los rodillos son accionados por motor (cadena o correa), así la carga avanza sola, a velocidad controlada. Es el que usamos para entrar y sacar piezas largas y pesadas de las granalladoras, con avance variable."])}
<h2>Cuándo conviene</h2>
{ul(["La carga tiene una base firme: perfiles, vigas, caños, chapas, cajas o pallets.","Hay que acumular piezas entre puestos o hacer un pulmón de trabajo.","Entrada y salida de equipos de proceso con piezas largas, como una <a href=\""+B+"/producto/granalladora-estructuras-metalicas/\">granalladora para estructuras metálicas</a>."])}
<p>Para material suelto, bolsas blandas o piezas chicas que caerían entre los rodillos conviene una <a href="{B}/producto/cinta-transportadora-plana-banda-goma/">cinta plana de banda de goma</a>.</p>
<h2>Cómo lo fabricamos</h2>
{ul(["Bastidor de acero, a la altura de trabajo que necesites, fijo o modular.",f"{ROD.capitalize()} con el diámetro y el paso adecuados al tamaño y peso de la carga.","Tramos rectos con topes y guías laterales; curvas y transferencias se estudian según el caso.","En los motorizados: motorreductor y transmisión por cadena o correa."])}
<h2>Qué necesitamos para cotizar</h2>
{ul(["qué se transporta: medidas, peso por pieza y cómo apoya;","largo y recorrido (rectas, curvas, desniveles);","por gravedad o motorizado, y altura de trabajo."])}
<p>Mirá también el resto de las {HUB} y los {CAT}.</p>
<p>Entrega en AMBA o despacho por el transporte que elijas.</p>
{wa("Transportador de rodillos",["Carga y peso","Largo","Gravedad o motorizado"])}
{faq([("¿Qué diferencia hay con una cinta transportadora?","En el transportador de rodillos la carga apoya directamente sobre los rodillos; en la cinta, sobre una banda. Los rodillos sirven para cargas con base firme; la banda, para todo lo demás."),("¿Sirve para vigas y caños largos?","Sí, es lo más habitual: se eligen el diámetro y el paso de los rodillos según el largo y el peso de la pieza."),("¿Venden rodillos sueltos?","Sí, fabricamos rodillos de acero a medida para caminos y cintas, también de otras marcas.")])}""")

P["noria"]=dict(slug="elevador-de-cangilones-noria", title="Elevador de cangilones (noria)",
 ytitle="Elevador de cangilones (noria) a medida | Roca Ingeniería",
 ymeta="Elevador de cangilones o noria para subir en vertical granos, granalla, arena y otros materiales a granel. Fabricación a medida y repuestos.",
 kw="elevador de cangilones",
 excerpt="<p>Elevador de cangilones o noria para subir material a granel en vertical, con banda y cangilones, fabricado a medida. También proveemos cangilones y repuestos.</p>",
 content=f"""<p>El <strong>elevador de cangilones</strong>, o <strong>noria</strong>, sube material a granel en vertical: una banda con <strong>cangilones</strong> (baldes) recorre una caja cerrada entre un tambor de pie y uno de cabeza; los cangilones se cargan abajo y descargan arriba. Ocupa muy poco espacio en planta comparado con una cinta inclinada que tenga que llegar a la misma altura.</p>
<h2>Cuándo conviene una noria</h2>
{ul(["Hay que subir material a granel a una tolva, silo o equipo en altura.","No hay espacio para una cinta inclinada larga.","El material tiene que viajar cerrado, sin polvo ni derrames."])}
<p>Todas nuestras granalladoras recirculan la granalla con una noria: en la <a href="{B}/producto/granalladora-gancho/">granalladora de gancho</a>, por ejemplo, el elevador de cangilones la sube hasta el separador y la tolva de las turbinas.</p>
<h2>Cómo la fabricamos</h2>
{ul(["Caja de pie, ramales y cabeza en chapa de acero, a la altura que necesites.","Tambor de cabeza motriz con motorreductor y tambor de pie con tensor.","Banda (cinta de noria); otras soluciones se estudian según el material y la temperatura.","Cangilones metálicos o plásticos según el material; inspección y limpieza en el pie."])}
<h2>Cangilones y repuestos</h2>
<p>Proveemos cangilones para norias propias y de otras marcas: <a href="{B}/producto/cangilon-plastico-reforzado-esquinas-gruesas/">reforzados con esquinas gruesas</a>, <a href="{B}/producto/cangilon-plastico-perfil-bajo-profundo/">de perfil bajo profundo</a>, <a href="{B}/producto/cangilon-plastico-descarga-45/">de descarga a 45°</a> y <a href="{B}/producto/cangilon-plastico-paredes-gruesas-labio-reforzado/">de paredes gruesas con labio reforzado</a>. Si tu elevador ya está instalado, lo revisamos con el servicio de {MANT}.</p>
<h2>Qué necesitamos para cotizar</h2>
{ul(["material y caudal;","altura entre la carga y la descarga;","temperatura del material y si es abrasivo;","si es una noria nueva o reposición (medidas del equipo actual)."])}
<p>Mirá también las {HUB} y los {CAT}.</p>
{wa("Elevador de cangilones (noria)",["Material","Caudal","Altura"])}
{faq([("¿Es de banda o de cadena?","Las que fabricamos son de banda con cangilones. Si tu material es muy caliente o muy pesado, lo estudiamos en cada caso."),("¿Venden cangilones sueltos?","Sí, para norias nuestras y de otras marcas."),("¿Qué es una cinta elevadora?","Es otra forma de llamar a una cinta que sube material. Para subir en vertical se usa la noria; para pendientes, una cinta con tacos o chevron."),("¿Dónde entregan?",ENTREGA)])}""")

P["monorriel"]=dict(slug="monorriel-aereo-transportador-de-ganchos", title="Monorriel aéreo transportador de ganchos",
 ytitle="Monorriel aéreo transportador de ganchos a medida | Roca",
 ymeta="Monorriel aéreo con ganchos para colgar y mover piezas entre puestos: granallado, pintura, lavado y armado. Diseño y fabricación a medida.",
 kw="monorriel aéreo",
 excerpt="<p>Monorriel aéreo con ganchos para colgar piezas y moverlas entre puestos de trabajo: carga, granallado, pintura y descarga. Fabricado a medida del recorrido y del peso.</p>",
 content=f"""<p>El <strong>monorriel aéreo</strong> (o <strong>transportador aéreo de ganchos</strong>) es un transportador colgado: un riel en altura por el que corren carros con <strong>ganchos</strong> de los que se cuelgan las piezas. Libera el piso, permite tratar las piezas por todas sus caras y las lleva de un puesto a otro —carga, granallado, pintura, secado, descarga— sin volver a manipularlas.</p>
<h2>Dónde se usa</h2>
{ul(["<strong>Granallado:</strong> es el sistema de nuestra <a href=\""+B+"/producto/granalladora-gancho/\">granalladora de gancho</a>, que entra la pieza colgada a la cámara, la gira frente a las turbinas y la saca limpia.","<strong>Pintura:</strong> como monorriel para pintura, lleva la pieza granallada a la cabina y al secado sin tocarla.","Lavado, desengrase, armado y depósito de piezas colgadas."])}
<h2>Cómo lo fabricamos</h2>
{ul(["Riel (viga) y estructura de soporte calculados para el peso por gancho y el recorrido.","Recorridos rectos y curvas según el layout; desvíos se estudian según el caso.","Carros y ganchos simples o dobles. En la granalladora de gancho, la pieza gira frente a las turbinas.","Movimiento manual o motorizado, según el ritmo de producción."])}
<h2>Qué necesitamos para cotizar</h2>
{ul(["medidas y peso máximo de las piezas a colgar;","recorrido: puestos que tiene que unir y planta disponible (un croquis alcanza);","altura libre de la nave y dónde se puede apoyar o colgar la estructura;","si es manual o motorizado y cuántas piezas por hora."])}
<p>Mirá también las {HUB} y los {CAT}.</p>
<p>El montaje en tu planta se coordina en cada caso.</p>
{wa("Monorriel aéreo de ganchos",["Peso por pieza","Medidas","Recorrido"])}
{faq([("¿Se puede sumar a una granalladora existente?","Sí, se diseña el recorrido para entrar y salir de la máquina y unirla con los otros puestos."),("¿Hace curvas?","Sí. Los desvíos se estudian según el caso."),("¿Es manual o motorizado?","Las dos opciones; depende del peso de las piezas y del ritmo de producción.")])}""")
json.dump(P,open("nuevas.json","w"),ensure_ascii=False,indent=1)
for k,v in P.items():
    import re; print(k, v["slug"], len(re.sub("<[^>]+>"," ",v["content"]).split()),"palabras")
