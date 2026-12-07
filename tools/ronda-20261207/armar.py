import json, re, urllib.parse
U='https://rocaingenieria.com.ar'
P=U+'/producto/'
def a(href,txt): return f'<a href="{href}">{txt}</a>'
def wa(texto,boton='Cotizar por WhatsApp'):
    return f'<p><a class="et_pb_button" href="https://wa.me/541139016625?text={urllib.parse.quote(texto)}">{boton}</a></p>'
def faq(items):
    return '<h2>Preguntas frecuentes</h2>\n'+'\n'.join(f'<h3>{q}</h3>\n<p>{r}</p>' for q,r in items)
def ul(items): return '<ul>\n'+'\n'.join(f'<li>{i}</li>' for i in items)+'\n</ul>'
def fix(c,reps):
    for x,y in reps:
        if x not in c: print('  AVISO no encontrado:',x[:60])
        c=c.replace(x,y)
    return c
def h1_a_h2(c): return re.sub(r'<h1>(.*?)</h1>',r'<h2>\1</h2>',c,flags=re.S)

TURB=(f"{a(P+'turbina-granallado-t4-monoblock/','turbina de granallado T4')}, "
      f"{a(P+'rueda-de-turbina/','rueda de turbina')}, {a(P+'rotor-de-turbina-de-granallado/','rotor')}, "
      f"{a(P+'caja-de-control-de-turbina-de-granallado/','caja de control')}, {a(P+'codo-de-turbina-de-granallado/','codo')} y "
      f"{a(P+'sapitos-de-turbina-de-granallado/','sapitos')}")
GRAN=f"{a(P+'granalla-acero-esferica-shot-peening/','granalla de acero esférica')} o {a(P+'granalla-de-acero-angular-steel-grit/','angular')}"
out={}

# ---------- 1. CINTAS TRANSPORTADORAS (reescritura completa) ----------
c=f'''<p>Roca Ingeniería diseña y fabrica <strong>cintas transportadoras industriales</strong> a medida: planas o inclinadas, fijas o móviles, para mover a granel o por unidad lo que necesite tu planta. Las fabricamos en nuestro taller, así que el repuesto y el servicio no dependen de importar nada.</p>
<p>Cada cinta se calcula según el material, el caudal, el largo y el desnivel. Por eso no vendemos un modelo de catálogo: te pedimos los datos del proceso y armamos la cinta que lo resuelve.</p>
<h2>Tipos de cintas transportadoras que fabricamos</h2>
{ul([
 '<strong>Cinta transportadora plana:</strong> para tramos horizontales, alimentación de máquinas, líneas de armado o clasificación.',
 '<strong>Cinta transportadora inclinada:</strong> para subir o bajar material entre niveles, con el ángulo que permite el material que se transporta. Si hace falta más pendiente, se usa banda con tacos o un elevador de cangilones.',
 '<strong>Cinta fija o móvil:</strong> fija para líneas de producción y móvil, sobre ruedas, para carga y descarga o para cambiar de punto de trabajo.',
 '<strong>Cinta con pesaje continuo:</strong> con balanza integrada para controlar en tiempo real cuánto material pasa, útil para dosificar, controlar stock y producción.',
 '<strong>Cinta para materiales a granel:</strong> arena, áridos, cereales, chips, granalla, residuos, materiales de reciclado y otros.',
])}
<h2>Componentes y repuestos de la cinta</h2>
<p>Fabricamos también los repuestos de la cinta, tanto para equipos nuestros como para cintas de otras marcas:</p>
{ul([
 f"{a(P+'rodillo-de-acero-cinta-transportadora/','Rodillos de acero')} para estaciones de carga y retorno.",
 f"{a(P+'sinfin-completo-espira-sobre-eje/','Sinfines completos')} y {a(P+'espira-sinfin-acero/','espiras de sinfín')}, cuando el transporte a granel se resuelve mejor con un sinfín que con una cinta.",
 f"{a(P+'cangilon-plastico-reforzado-esquinas-gruesas/','Cangilones plásticos')} para elevadores, cuando el material tiene que subir en vertical: {a(P+'cangilon-plastico-perfil-bajo-profundo/','perfil bajo profundo')}, {a(P+'cangilon-plastico-descarga-45/','descarga a 45°')} y {a(P+'cangilon-plastico-paredes-gruesas-labio-reforzado/','paredes gruesas y labio reforzado')}.",
 f"{a(P+'espira-sinfin-xar450/','Espira en XAR 450 antidesgaste')} para materiales abrasivos.",
])}
<p>Si tu cinta ya está instalada y necesitás que la revisemos o la pongamos a punto, mirá nuestro servicio de {a(U+'/mantenimiento-industrial-integral/','mantenimiento industrial integral')}.</p>
<h2>Cintas transportadoras para granallado y aspiración</h2>
<p>Integramos cintas a nuestros equipos de proceso: alimentación y salida de las {a(P+'granalladora-estructuras-metalicas/','granalladoras para estructuras metálicas')}, carga de {a(P+'granalladora-de-cinta-rotativa-industrial-tumblast-linea-cg/','granalladoras de cinta rotativa')} y transporte de polvo recuperado por {a(P+'ciclones-separadores-aspiracion-industrial/','ciclones')} y {a(P+'aspirador-de-manga/','aspiradores de mangas')}.</p>
<h2>Qué necesitamos para cotizar tu cinta transportadora</h2>
{ul([
 'qué material vas a transportar (y si es abrasivo, húmedo, caliente o pegajoso);',
 'caudal en toneladas o kilos por hora, o piezas por minuto;',
 'largo total, ancho disponible y desnivel entre la carga y la descarga;',
 'si es fija o móvil, y cómo se carga (tolva, máquina, manual);',
 'si necesitás pesaje, tacos o laterales de contención.',
])}
<p>Con eso te pasamos una propuesta con el diseño y el plazo. Si tenés un plano, un croquis o fotos del lugar, mandalos: ayudan mucho.</p>
{wa('Hola, quiero cotizar una cinta transportadora. Material: ___ Caudal: ___ Largo: ___ Desnivel: ___')}
{faq([
 ('¿Fabrican cintas transportadoras a medida?','Sí. Cada cinta se diseña para el material, el caudal y el espacio de tu planta. No trabajamos con medidas fijas de catálogo.'),
 ('¿Hacen cintas inclinadas?','Sí, con inclinación ascendente o descendente. El ángulo máximo depende del material: cuando hace falta subir más, se usa banda con tacos o un elevador de cangilones.'),
 ('¿Pueden pesar el material mientras pasa?','Sí. Podemos integrar un sistema de pesaje continuo para medir en tiempo real cuánto material pasa por la cinta.'),
 ('¿Venden repuestos para cintas de otras marcas?','Sí. Fabricamos rodillos, cangilones, sinfines y otras piezas según la pieza original o tus medidas.'),
 ('¿Dónde entregan?','Entregamos en AMBA o despachamos por el transporte que indique el cliente. La instalación se coordina en cada caso.'),
])}'''
out['cintas-transportadoras']=dict(content=c,
  ytitle='Cintas transportadoras industriales a medida | Roca Ingeniería',
  ymeta='Fabricamos cintas transportadoras industriales a medida: planas, inclinadas, fijas o móviles, con pesaje continuo. Repuestos y servicio propio. Cotizá por WhatsApp.',
  kw='cintas transportadoras')

# ---------- 2. GRANALLADORA DE GANCHO ----------
c=open('granalladora-gancho.html').read()
c=h1_a_h2(c)
c=fix(c,[('Mientras algunas sistemas','Mientras algunos sistemas'),('granalla esferica SHOT','granalla esférica SHOT'),
 ('piezas de fundicion o forja','piezas de fundición o forja'),('llantas de vehiculos y agricolas','llantas de vehículos y agrícolas'),
 ('electrodomesticos, linea blanca','electrodomésticos, línea blanca'),('> linea CA</a>','> línea CA</a>'),('>linea CL</a>','>línea CL</a>')])
c+=f'''
<h2>Turbinas y repuestos de la granalladora de gancho</h2>
<p>Las gancheras de Roca trabajan con turbinas centrífugas de fabricación propia. Todas las piezas de desgaste se fabrican en nuestro taller y se consiguen en Argentina: {TURB}. Así el equipo no queda parado esperando un repuesto importado.</p>
<p>Para que la turbina rinda y dure, usá {GRAN} de granulometría correcta, y protegé al operario con {a(P+'guantes-para-granallado-latex/','guantes para granallado')}. Si tu planta ya tiene una granalladora de otra marca, también hacemos el {a(U+'/mantenimiento-industrial-integral/','mantenimiento integral')} y fabricamos sus repuestos.</p>
<h2>¿Gancho, cinta rotativa o estructuras?</h2>
{ul([
 '<strong>Granalladora de gancho:</strong> piezas que no pueden golpearse entre sí, pesadas o de geometría compleja.',
 f"<strong>{a(P+'granalladora-de-cinta-rotativa-industrial-tumblast-linea-cg/','Granalladora de cinta de goma (tumblast)')}:</strong> lotes de piezas chicas y medianas que sí pueden voltearse, como tornillería, forja y fundición.",
 f"<strong>{a(P+'granalladora-estructuras-metalicas/','Granalladora para estructuras metálicas')}:</strong> perfiles, vigas y chapas en paso continuo.",
 f"<strong>{a(P+'cuartos-de-granallado-y-arenado/','Cuarto de granallado')}:</strong> piezas muy grandes o producción baja y variada.",
])}
<h2>Qué necesitamos para cotizar tu granalladora de gancho</h2>
{ul(['tipo de pieza y material (con fotos si podés);','medidas y peso máximo por pieza y por carga en el gancho;','producción que necesitás (piezas o kilos por hora o por turno);','qué acabado buscás: limpieza, decapado, anclaje para pintura o shot peening;','tensión disponible en planta y espacio para el equipo.'])}
{wa('Hola, quiero cotizar una granalladora de gancho. Pieza: ___ Peso máximo: ___ Producción: ___')}
{faq([
 ('¿Qué piezas conviene granallar en una ganchera?','Piezas que no pueden golpearse entre sí, pesadas o de geometría compleja: fundición y forja de alto peso, piezas mecanizadas, engranajes, cuadros de bicicleta, llantas y piezas de línea blanca.'),
 ('¿Necesita aire comprimido?','No. La proyección del abrasivo la hacen turbinas centrífugas con motor eléctrico, sin compresor.'),
 ('¿Qué abrasivo usa?',f'{GRAN}, según el acabado que necesites: esférica para limpieza y shot peening, angular para anclaje de pintura.'),
 ('¿Fabrican los repuestos de la turbina?',f'Sí. Fabricamos {TURB}, para equipos Roca y adaptables a otras marcas.'),
 ('¿Cómo se controla el polvo?',f"Con un sistema de aspiración con {a(P+'ciclones-separadores-aspiracion-industrial/','ciclón')} y {a(P+'aspiradores-polv-cartuchos-filtrantes/','aspirador de cartuchos')}, que deja el ambiente de trabajo limpio."),
])}'''
out['granalladora-gancho']=dict(content=c,
  ytitle='Granalladora de gancho (ganchera) serie GAN | Fabricante | Roca',
  ymeta='Granalladora de gancho o ganchera serie GAN con turbinas propias, sin aire comprimido. Para piezas pesadas o que no pueden golpearse. Repuestos en Argentina. Cotizá.',
  kw='granalladora de gancho')

# ---------- 3. GRANALLADORA ESTRUCTURAS ----------
c=open('granalladora-estructuras-metalicas.html').read()
c=h1_a_h2(c)
c=fix(c,[('representan un desafio','representan un desafío'),('Al aumentar la produccion se genera un cuello de botella en esta actvidad','Al aumentar la producción, esta etapa se vuelve un cuello de botella'),
 ('productividad de su fabrica','productividad de su fábrica'),('cadena aerea motorizado','cadena aérea motorizada'),('sean atacados','sean atacadas'),
 ('segun necesidad','según necesidad'),('vida util de la máquina','vida útil de la máquina'),('El esquema de aspiracion','El esquema de aspiración'),('linea CA','línea CA'),('linea CL','línea CL'),('recolección del polvo eficaz','recolección eficaz del polvo')])
c+=f'''
<h2>Turbinas y repuestos para la granalladora de estructuras</h2>
<p>Cada granalladora de estructuras lleva varias turbinas centrífugas de fabricación propia. Las piezas de desgaste se fabrican en nuestro taller y se reponen sin importar: {TURB}. Esto baja el tiempo de parada y el costo de mantenimiento por tonelada granallada.</p>
<p>El transporte de entrada y salida se hace con camino de rodillos o cadena, y podemos sumar {a(P+'cintas-transportadoras/','cintas transportadoras')} para integrar la línea. Para la mezcla operativa usamos {GRAN}, que también vendemos en stock.</p>
<h2>Qué piezas se procesan</h2>
{ul(['vigas, perfiles laminados y estructuras soldadas;','chapas y planchuelas antes de corte, plegado o pintura;','tubos y barras;','estructuras para galpones, puentes, torres y equipos;','bloques y piezas navales.'])}
<h2>Qué necesitamos para cotizar tu granalladora de estructuras</h2>
{ul(['sección máxima de pieza (ancho y alto de la ventana de paso) y largo máximo;','peso por metro o por pieza;','producción esperada (metros por hora o toneladas por turno);','grado de limpieza que pide tu especificación de pintura (por ejemplo Sa 2½);','si la línea sigue a cabina de pintura y el espacio disponible.'])}
{wa('Hola, quiero cotizar una granalladora para estructuras metálicas. Sección máxima: ___ Largo: ___ Producción: ___')}
{faq([
 ('¿Qué grado de limpieza se logra?','Según la velocidad de avance y el abrasivo, de Sa 2 a Sa 3. La velocidad se regula con variador desde el tablero para ajustar el grado que pide tu especificación.'),
 ('¿Hay que dar vuelta la pieza?','No. Las turbinas están dispuestas en distintos ángulos para granallar todas las caras en una sola pasada.'),
 ('¿Se puede conectar a la cabina de pintura?','Sí. El diseño de paso continuo permite que la pieza salga granallada, soplada y lista para pintar en la misma línea.'),
 ('¿Fabrican los repuestos?',f'Sí. Fabricamos {TURB}, además del blindaje interno de la cámara.'),
 ('¿Cómo se maneja el polvo?',f"Con {a(P+'aspirador-de-manga/','filtros de mangas')} o {a(P+'aspiradores-polv-cartuchos-filtrantes/','de cartuchos')}, con {a(P+'ciclones-separadores-aspiracion-industrial/','ciclones')} y {a(P+'filtro-multibolsa/','filtros multibolsa')} de seguridad."),
])}'''
out['granalladora-estructuras-metalicas']=dict(content=c,
  ytitle='Granalladora para estructuras metálicas, vigas y chapas | Roca',
  ymeta='Granalladora de paso continuo para vigas, perfiles y chapas: Sa 2 a Sa 3 en una pasada, lista para pintar. Turbinas y repuestos de fabricación propia. Cotizá.',
  kw='granalladora para estructuras metálicas')

# ---------- 4. TUMBLAST = CINTA DE GOMA ----------
c=open('granalladora-de-cinta-rotativa-industrial-tumblast-linea-cg.html').read()
c=h1_a_h2(c)
c=fix(c,[('una o dos turbinas ccentrifugas','una o dos turbinas centrífugas'),('excelente eficiencia energetica','excelente eficiencia energética'),
 ('equipos estan equipados','equipos están equipados'),('linea CA','línea CA'),('linea CL','línea CL'),('ciclones de retencion</a> para maxima','ciclones de retención</a> para máxima')])
c+=f'''
<h2>Granalladora de cinta de goma o de eslabones de acero</h2>
<p>La línea CG se fabrica con dos tipos de cinta, según la pieza:</p>
{ul(['<strong>Cinta de goma:</strong> la más usada. Trata la pieza con más cuidado y es la indicada para tornillería, piezas de aluminio, inyección y fundición chica.','<strong>Cinta de eslabones de acero:</strong> para piezas pesadas, con aristas o calientes, como forja, donde la goma se desgastaría rápido.'])}
<p>Las dos versiones usan las mismas turbinas, el mismo sistema de recuperación de abrasivo y la misma aspiración.</p>
<h2>Turbinas y repuestos de la granalladora de cinta</h2>
<p>Fabricamos todas las piezas de desgaste en nuestro taller: {TURB}. También reponemos la cinta y el blindaje interno. Si tu tumblast es de otra marca, te fabricamos los repuestos según la pieza original.</p>
<h2>Qué necesitamos para cotizar tu granalladora de cinta</h2>
{ul(['tipo de pieza, material y fotos;','peso unitario máximo y peso por carga;','producción por hora o por turno;','acabado: limpieza, rebabado, decapado o anclaje;','si las piezas pueden golpearse entre sí (si no, conviene una granalladora de gancho).'])}
{wa('Hola, quiero cotizar una granalladora de cinta (tumblast). Pieza: ___ Peso por carga: ___ Producción: ___')}
{faq([
 ('¿Qué es una granalladora tumblast?','Es una granalladora de cinta rotativa: la cinta hace girar un lote de piezas mientras las turbinas proyectan abrasivo, así se limpian todas las caras sin intervención manual.'),
 ('¿Cinta de goma o de acero?','Goma para la mayoría de las piezas chicas y medianas; eslabones de acero para piezas pesadas, con aristas o calientes.'),
 ('¿Qué modelo necesito?','Depende del peso por carga y de la producción. En la tabla de la línea CG tenés el peso total por carga de cada modelo; mandanos tus datos y te recomendamos uno.'),
 ('¿Qué pasa con las piezas que no pueden golpearse?',f"Para esas usamos la {a(P+'granalladora-gancho/','granalladora de gancho')}, que las procesa colgadas, sin contacto entre sí."),
 ('¿Fabrican los repuestos?',f'Sí: {TURB}, además de la cinta y el blindaje.'),
])}'''
out['granalladora-de-cinta-rotativa-industrial-tumblast-linea-cg']=dict(content=c,
  ytitle='Granalladora de cinta de goma (tumblast) línea CG | Roca',
  ymeta='Granalladora de cinta de goma o de eslabones (tumblast) línea CG, de 1 o 2 turbinas, para piezas a granel. Fabricante con repuestos propios. Cotizá por WhatsApp.',
  kw='granalladora de cinta de goma')

# ---------- 5. GRANALLA ----------
GFAQ=lambda tipo:[('¿Cuánto cuesta la granalla de acero?','USD 1,35 por kg + IVA (USD 1,63 por kg con IVA incluido), con entrega en AMBA o despacho por el transporte que indique el cliente.'),
 ('¿Tienen stock?','Sí, trabajamos con granalla en stock. Consultá por WhatsApp la granulometría que necesitás.'),
 ('¿Esférica o angular?',f"Esférica para limpieza, shot peening y acabado liso; angular para anclaje de pintura y decapado agresivo. Mirá la {a(U+'/granalla-de-acero/','guía completa de granalla de acero')}."),
 ('¿En qué máquinas se usa?',f"En granalladoras de turbina como las de {a(P+'granalladora-gancho/','gancho')}, de {a(P+'granalladora-de-cinta-rotativa-industrial-tumblast-linea-cg/','cinta de goma')} y de {a(P+'granalladora-estructuras-metalicas/','estructuras')}, y en equipos de aire comprimido.")]
for k,tipo,reps in [('granalla-acero-esferica-shot-peening','esférica',[('<strong>Granalla de acero esferica</strong> consiste','<strong>granalla de acero esférica</strong> consiste'),('de la granalla de acero esferica:','de la granalla de acero esférica:'),('Hace click aqui','Mirá la granalla angular')]),
                    ('granalla-de-acero-angular-steel-grit','angular',[('es utilizada para ataca la superficie','se usa para atacar la superficie'),('caracteristicas','características'),('para retencion de jabones','para retención de jabones'),('<strong>Granalla de acero esferica,</strong>','<strong>granalla de acero esférica,</strong>')])]:
    c=open(k+'.html').read()
    c=fix(c,reps+[(' Consultá descuentos por volumen.','')])
    c+='\n'+faq(GFAQ(tipo))
    out[k]=dict(content=c)
out['granalla-acero-esferica-shot-peening'].update(ytitle='Granalla de acero esférica USD 1,35/kg + IVA | S-110 a S-660',
  ymeta='Granalla de acero esférica SAE J444, S-110 a S-660, en stock. USD 1,35/kg + IVA (USD 1,63 con IVA). Entrega en AMBA o con tu transporte. Cotizá por WhatsApp.')
out['granalla-de-acero-angular-steel-grit'].update(ytitle='Granalla de acero angular USD 1,35/kg + IVA | G-16 a G-120',
  ymeta='Granalla de acero angular SAE J444, G-16 a G-120, para anclaje y decapado. USD 1,35/kg + IVA (USD 1,63 con IVA). Entrega en AMBA. Cotizá por WhatsApp.')
json.dump(out,open('cambios.json','w'),ensure_ascii=False)
for k,v in out.items(): print(k,len(re.sub('<[^>]+>',' ',v['content']).split()),'palabras',len(v.get('ytitle','')),len(v.get('ymeta','')))
