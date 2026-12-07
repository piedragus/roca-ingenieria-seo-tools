import json,urllib.parse,re
P='https://rocaingenieria.com.ar/producto/'
def a(s,t): return f'<a href="{P}{s}/">{t}</a>'
def ul(i): return '<ul>\n'+'\n'.join(f'<li>{x}</li>' for x in i)+'\n</ul>'
wa=f'<p><a class="et_pb_button" href="https://wa.me/541139016625?text={urllib.parse.quote("Hola, quiero cotizar una granalladora. Pieza: ___ Medidas/peso: ___ Producción: ___")}">Cotizar por WhatsApp</a></p>'
rows=[
 (a('granalladora-de-cinta-rotativa-industrial-tumblast-linea-cg','Cinta de goma (tumblast), línea CG'),'Lotes de piezas chicas y medianas que pueden golpearse: tornillería, fundición, forja, estampado','Por lotes (batch)','Turbina'),
 (a('tambor-rotativo','Tambor rotativo'),'Piezas de fundición que además necesitan tamboreo para sacar rebabas y arena de noyos','Por lotes','Turbina'),
 (a('granalladora-gancho','Gancho o ganchera, serie GAN'),'Piezas pesadas, de geometría compleja o que no pueden golpearse; se cuelgan y giran','Por lotes o continua con monorriel','Turbina'),
 (a('granalladora-mesa-rotativa-plato-giratorio','Mesa rotativa (plato giratorio), línea DIS'),'Piezas planas o delicadas que se apoyan: moldes, matrices, discos, bridas','Por ciclos','Turbina'),
 (a('granalladora-estructuras-metalicas','Estructuras, perfiles y chapas'),'Vigas, perfiles, chapas y estructuras soldadas, con camino de rodillos','Continua','Turbina'),
 ('Tubos y caños','Caños de acero por fuera (el tubo avanza girando) y por dentro','Continua','Turbina o aire comprimido'),
 (a('cuartos-de-granallado-y-arenado','Cuarto de granallado'),'Piezas muy grandes o producción variada: tanques, chasis, estructuras de gran porte','Manual','Aire comprimido'),
 (a('cabinas-por-succion','Cabina de granallado'),'Piezas chicas, retoques y trabajos de precisión','Manual','Aire comprimido'),
 (a('tolva-250','Tolva portátil'),'Trabajos en obra o en piezas que no se pueden mover','Manual','Aire comprimido'),
]
tabla='<div style="overflow-x:auto"><table>\n<thead><tr><th>Tipo de granalladora</th><th>Para qué piezas</th><th>Producción</th><th>Impulsión</th></tr></thead>\n<tbody>\n'+'\n'.join(f'<tr><td>{r[0]}</td><td>{r[1]}</td><td>{r[2]}</td><td>{r[3]}</td></tr>' for r in rows)+'\n</tbody></table></div>'
faq=[('¿Qué es una granalladora?','Es una máquina que proyecta granalla (abrasivo metálico) a alta velocidad contra una pieza para limpiarla: saca óxido, calamina, arena de fundición y pintura vieja, y deja el perfil de anclaje para pintar. La granalla se recupera, se limpia y se vuelve a usar.'),
('¿Qué tipos de granalladoras hay?','Por turbina: de cinta (tumblast), tambor, gancho, mesa rotativa, de paso continuo para estructuras y chapas, y para tubos. Por aire comprimido: cuartos de granallado, cabinas y tolvas portátiles.'),
('¿Turbina o aire comprimido?','La turbina conviene cuando hay producción: proyecta mucha más granalla con mucha menos energía y no depende del operario. El aire comprimido conviene para piezas muy grandes, producción variada o trabajos en obra.'),
('¿Cómo elijo el tipo de granalladora?','Empezá por la pieza: si puede golpearse, si se puede colgar o apoyar, cuánto mide y pesa, y cuántas piezas por turno necesitás. Con eso se define el tipo; después se ajustan potencia de turbinas, filtro y automatización.'),
('¿Hacen granalladoras a medida?','Sí. Diseñamos y fabricamos en nuestro taller, con turbinas, repuestos y colectores de polvo propios, y adaptamos cada equipo a tu pieza y tu producción.'),
('¿Fabrican los repuestos?',f'Sí: {a("turbina-granallado-t4-monoblock","turbinas")}, {a("rueda-de-turbina","ruedas")}, {a("rotor-de-turbina-de-granallado","rotores")}, {a("caja-de-control-de-turbina-de-granallado","cajas de control")}, {a("cangilon-plastico-reforzado-esquinas-gruesas","cangilones")}, {a("cintas-transportadoras","cintas")} y revestimientos, también para equipos de otras marcas.')]
faqh='<h2>Preguntas frecuentes sobre granalladoras</h2>\n'+'\n'.join(f'<h3>{q}</h3>\n<p>{r}</p>' for q,r in faq)
html=f'''<p>Roca Ingeniería diseña y fabrica <strong>granalladoras industriales</strong> por turbina y por aire comprimido para limpiar y preparar superficies: sacan óxido, calamina, arena de fundición y pintura vieja, y dejan la pieza lista para pintar, revestir o mecanizar. Hacemos las turbinas, los repuestos y los colectores de polvo en nuestro taller.</p>
<p>No hay una granalladora que sirva para todo: el tipo correcto depende de la pieza. En esta guía te mostramos los tipos de granalladoras que fabricamos y cómo elegir la tuya.</p>
<h2>Tipos de granalladoras</h2>
{tabla}
<h2>Cómo elegir el tipo de granalladora</h2>
<p>Respondé estas preguntas en orden; casi siempre definen el tipo de máquina:</p>
<ol>
<li><strong>¿La pieza tolera golpes?</strong> Si sí y son lotes de piezas chicas, va {a('granalladora-de-cinta-rotativa-industrial-tumblast-linea-cg','cinta de goma')} o {a('tambor-rotativo','tambor')}. Si no, gancho o mesa rotativa.</li>
<li><strong>¿Se cuelga o se apoya?</strong> Las piezas con agujeros o puntos de enganche, pesadas o de formas complejas van en {a('granalladora-gancho','gancho')}. Las planas o delicadas que se apoyan van en {a('granalladora-mesa-rotativa-plato-giratorio','mesa rotativa')}.</li>
<li><strong>¿Es larga y pasa de a una?</strong> Perfiles, vigas, chapas y estructuras van en una {a('granalladora-estructuras-metalicas','granalladora de paso continuo')}. Los caños, en una máquina para tubos.</li>
<li><strong>¿Es muy grande o la producción es variada?</strong> Un {a('cuartos-de-granallado-y-arenado','cuarto de granallado')} por aire comprimido. Para trabajos en obra, una {a('tolva-250','tolva portátil')}.</li>
<li><strong>¿Cuánto tenés que producir?</strong> Con la producción por turno se define si el equipo es por lotes o continuo, cuántas turbinas lleva y de qué potencia.</li>
</ol>
<h2>Turbina o aire comprimido</h2>
{ul(['<strong>Por turbina:</strong> una rueda centrífuga lanza la granalla. Es el sistema para producción: mucho caudal de abrasivo, bajo consumo de energía y resultados repetibles. Lo usan las líneas de cinta, gancho, mesa, estructuras y tubos.','<strong>Por aire comprimido:</strong> el abrasivo sale por una boquilla que maneja el operario. Es más flexible y sirve para piezas enormes, retoques o trabajos en obra, pero produce menos y consume más energía.'])}
<h2>Recuperación del abrasivo</h2>
<p>Una granalladora eficiente no solo proyecta abrasivo: lo junta, lo eleva, lo limpia y lo devuelve a la turbina o a la tolva. Nuestros equipos llevan elevador de cangilones y separador de abrasivo, que sacan el polvo y la granalla partida y reutilizan solo el abrasivo útil. Así el proceso es más rápido, la terminación más pareja y el consumo de granalla menor.</p>
<h2>Granalla esférica o angular</h2>
<p>Todos nuestros equipos trabajan con granalla de acero. La {a('granalla-de-acero-angular-steel-grit','granalla angular (grit)')} limpia a fondo y genera perfil de anclaje para pintura o revestimientos. La {a('granalla-acero-esferica-shot-peening','granalla esférica (shot)')} se usa para limpiar fundición, descascarar y hacer shot peening, con un acabado parejo. Vendemos las dos en stock: mirá la <a href="https://rocaingenieria.com.ar/granalla-de-acero/">guía de granalla de acero</a>.</p>
<h2>Aspiración de polvo integrada</h2>
<p>El granallado genera mucho polvo. Todas nuestras granalladoras se integran con nuestros colectores de cartuchos ({a('aspiradores-polv-cartuchos-filtrantes','línea CA')} y {a('aspiradores-de-polvo-con-cartuchos-verticales','línea CL')}) y, cuando hace falta, con {a('ciclones-separadores-aspiracion-industrial','ciclones')}. La cabina queda en depresión, el polvo no sale al ambiente, las turbinas duran más y el proceso es más estable.</p>
<h2>Por qué elegir una granalladora Roca</h2>
{ul([f"<strong>Turbinas propias:</strong> {a('turbina-granallado-t4-monoblock','turbinas')} con piezas de fundición de alta resistencia al desgaste.","<strong>Mantenimiento simple:</strong> accesos pensados para el service y revestimientos internos de fácil recambio.",'<strong>Fabricación nacional:</strong> <a href="https://rocaingenieria.com.ar/repuestos/">repuestos</a> disponibles y asistencia técnica directa de fábrica, sin intermediarios.'])}
<h2>Qué necesitamos para cotizar tu granalladora</h2>
{ul(['tipo de pieza, material y fotos;','medidas y peso máximos;','producción por hora o por turno;','qué tenés que sacar (óxido, calamina, arena, pintura) y qué terminación buscás;','tensión disponible y espacio en planta.'])}
{wa}
{faqh}'''
ytitle='Granalladoras industriales: tipos y cómo elegir | Roca'
ymeta='Fabricamos granalladoras de turbina y aire comprimido: cinta, gancho, mesa rotativa, estructuras, tubos y cuartos. Guía para elegir la tuya.'
schema={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub('<[^>]+>','',r)}} for q,r in faq]}
html+='\n<script type="application/ld+json">'+json.dumps(schema,ensure_ascii=False)+'</script>'
json.dump({'html':html,'ytitle':ytitle,'ymeta':ymeta},open('hub.json','w'),ensure_ascii=False)
print(len(re.sub('<[^>]+>',' ',html).split()),len(ytitle),len(ymeta))
