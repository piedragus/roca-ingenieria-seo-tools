import json, urllib.parse
U='https://rocaingenieria.com.ar'; P=U+'/producto/'
def a(h,t): return f'<a href="{h}">{t}</a>'
def ul(i): return '<ul>\n'+'\n'.join(f'<li>{x}</li>' for x in i)+'\n</ul>'
def wa(t): return f'<p><a class="et_pb_button" href="https://wa.me/541139016625?text={urllib.parse.quote(t)}">Cotizar por WhatsApp</a></p>'
def faq(it): return '<h2>Preguntas frecuentes</h2>\n'+'\n'.join(f'<h3>{q}</h3>\n<p>{r}</p>' for q,r in it)
TURB=(f"{a(P+'turbina-granallado-t4-monoblock/','turbinas')}, {a(P+'rueda-de-turbina/','ruedas')}, {a(P+'rotor-de-turbina-de-granallado/','rotores')}, "
      f"{a(P+'caja-de-control-de-turbina-de-granallado/','cajas de control')}, {a(P+'codo-de-turbina-de-granallado/','codos')} y {a(P+'sapitos-de-turbina-de-granallado/','sapitos')}")
GRAN=f"{a(P+'granalla-acero-esferica-shot-peening/','granalla de acero esférica')} o {a(P+'granalla-de-acero-angular-steel-grit/','angular')}"
out={}
mesa=f'''<p>La <strong>granalladora de mesa rotativa</strong> (o de plato giratorio) de Roca Ingeniería, línea DIS, granalla piezas que se apoyan sobre un plato que gira debajo del chorro de una turbina. Es la solución para piezas planas, pesadas o delicadas que <strong>no pueden voltearse ni golpearse entre sí</strong>, y que tampoco conviene colgar en una {a(P+'granalladora-gancho/','granalladora de gancho')}.</p>
<p>Fabricamos estos equipos a medida en nuestro taller, con turbinas y repuestos propios, y los exportamos: las fotos de esta página son de una DIS 1-10 1X10 instalada en México para granallar matrices de extrusión de aluminio.</p>
<h2>Cómo funciona la granalladora de mesa rotativa</h2>
<p>El operario carga las piezas sobre el plato con la puerta abierta. Al cerrar, el plato gira y una turbina inclinada proyecta granalla sobre la superficie expuesta. Cuando termina el ciclo se da vuelta la pieza, si hace falta granallar la otra cara, y se repite.</p>
<figure style="max-width:480px;margin:1.5em auto"><img src="https://rocaingenieria.com.ar/wp-content/uploads/2026/12/mesa-rotativa-plato-matrices-extrusion.jpg" alt="Plato giratorio de granalladora de mesa rotativa cargado con matrices de extrusión" width="899" height="1599" loading="lazy"><figcaption>Plato giratorio de una DIS 1-10 1X10 cargado con matrices de extrusión de aluminio, en una planta de México.</figcaption></figure>
<p>El plato gira apoyado en una crapodina central y rodamientos de soporte, dimensionados según el diámetro y el peso de la carga.</p>
<figure style="max-width:480px;margin:1.5em auto"><img src="https://rocaingenieria.com.ar/wp-content/uploads/2026/12/granalladora-mesa-rotativa-roca-tablero.jpg" alt="Granalladora de mesa rotativa Roca instalada, con elevador de cangilones, plataforma y tablero eléctrico" width="899" height="1599" loading="lazy"><figcaption>DIS 1-10 1X10 instalada en México: cabina, elevador de cangilones con plataforma de mantenimiento y tablero de comando.</figcaption></figure>
<h2>Modelos de la línea DIS</h2>
<p>El nombre del modelo dice cómo es la máquina: <strong>DIS 1-20 3X15</strong> es una mesa de Ø2.000 mm con 3 turbinas de 15 HP.</p>
<div style="overflow-x:auto"><table>
<thead><tr><th>Modelo</th><th>Diámetro del plato</th><th>Altura máxima de pieza</th><th>Peso máximo sobre el plato</th><th>Turbinas</th></tr></thead>
<tbody>
<tr><td>DIS 1-6 1X5,5</td><td>660 mm</td><td>400 mm</td><td>100 kg</td><td>1 turbina T2 de 5,5 HP</td></tr>
<tr><td>DIS 1-6 1X7,5</td><td>660 mm</td><td>400 mm</td><td>100 kg</td><td>1 turbina T3 de 7,5 HP</td></tr>
<tr><td>DIS 1-10 1X10</td><td>1.000 mm</td><td>500 mm</td><td>500 kg</td><td>1 turbina T3 de 10 HP</td></tr>
<tr><td>DIS 1-16 1X20</td><td>1.600 mm</td><td>500 mm</td><td>600 kg</td><td>1 turbina T4 de 20 HP</td></tr>
<tr><td>DIS 1-20 3X15</td><td>2.000 mm</td><td>750 mm</td><td>850 kg</td><td>3 turbinas T3 de 15 HP</td></tr>
</tbody></table></div>
<p>La <strong>DIS 1-15 1X7,5</strong> es nuestro modelo económico: plato grande, una sola turbina de 7,5 HP y carga de hasta 300 kg, pensada para piezas anchas y livianas. La entregamos en 2025 a una empresa de servicios de granallado del Gran Buenos Aires: cabina de 2,3 × 2,2 × 2,05 m, aspirador de cartuchos 1CL-3 y ciclo automático.</p>
<p>Todas las turbinas son de fabricación propia, con acople directo al motor. Si tus piezas no entran en ninguno de estos modelos, diseñamos la mesa a medida.</p>
<h2>Tiempos de granallado de referencia</h2>
<p>El ciclo se regula con un temporizador. Los tiempos dependen del material, de la forma de la pieza y del abrasivo:</p>
{ul(['Llantas de aluminio: 1 a 3 minutos.','Aluminio y latón: 2 a 10 minutos.','Fundición gris y nodular: 3 a 15 minutos.','Forja: 3 a 15 minutos.','Moldes de fundición para botellas de vidrio: 2 a 8 minutos, según la complejidad del molde.'])}
<p>Para granallar una pieza completa hacen falta como mínimo dos ciclos: primero una cara y después la que quedó apoyada.</p>
<p>En los modelos grandes el ciclo es automático: con las piezas cargadas se cierra la puerta (opcionalmente neumática), se presiona "ciclo", arrancan la turbina y el giro del plato y, al cumplirse el tiempo, se corta la granalla y se detiene la turbina antes de abrir.</p>
<h2>Qué incluye el equipo</h2>
{ul(['Cabina de chapa de acero de 6 a 13 mm, con puerta de carga y traba de cierre.','Revestimiento interno de goma y fundición antiabrasiva.',f"Turbina de granallado de fabricación propia, con acople directo al motor.",'Elevador de cangilones con accionamiento.','Separador de polvo con válvula de descarga de abrasivo y decantador de granalla.',f"{a(P+'aspiradores-polv-cartuchos-filtrantes/','Aspirador de polvo de cartuchos')} línea CA.",'Tablero eléctrico de comando y potencia.','Opcional: cargador automático de granalla y juego de repuestos de turbina.'])}
<h2>Qué piezas se granallan en una mesa rotativa</h2>
{ul(['moldes y matrices (por ejemplo, moldes para vidrio y matrices de extrusión);','piezas planas: discos, bridas, tapas, placas;','engranajes y piezas mecanizadas que no pueden golpearse;','piezas de fundición y forja de tamaño mediano;','piezas para shot peening en una cara.'])}
<h2>Turbinas, repuestos y abrasivo</h2>
<p>Fabricamos las piezas de desgaste en nuestro taller: {TURB}. También reponemos el plato giratorio y el revestimiento. Para el proceso usamos {GRAN}, que vendemos en stock.</p>
<h2>¿Mesa rotativa, gancho o cinta?</h2>
{ul(['<strong>Mesa rotativa:</strong> piezas planas o delicadas que se apoyan y no se voltean.',f"<strong>{a(P+'granalladora-gancho/','Gancho')}:</strong> piezas que se cuelgan, pesadas o de geometría compleja.",f"<strong>{a(P+'granalladora-de-cinta-rotativa-industrial-tumblast-linea-cg/','Cinta de goma (tumblast)')}:</strong> lotes de piezas chicas que sí pueden golpearse."])}
<h2>Qué necesitamos para cotizar tu granalladora de mesa rotativa</h2>
{ul(['tipo de pieza, material y fotos;','medidas máximas (diámetro y altura) y peso por pieza;','cuántas piezas entran por carga y producción por turno;','acabado buscado: limpieza, anclaje o shot peening;','tensión disponible en planta.'])}
{wa('Hola, quiero cotizar una granalladora de mesa rotativa. Pieza: ___ Medida máxima: ___ Peso: ___ Producción: ___')}
{faq([('¿Para qué sirve una granalladora de mesa rotativa?','Para granallar piezas que se apoyan sobre un plato giratorio y no pueden voltearse ni golpearse: moldes, matrices, discos, bridas y piezas planas o delicadas.'),
('¿Qué tamaños de mesa fabrican?','La línea DIS va de platos de Ø660 mm con 100 kg de carga hasta Ø2.000 mm con 850 kg, con 1 a 3 turbinas de 5,5 a 20 HP, incluido un modelo económico de Ø1.600 mm con una turbina de 7,5 HP. También hacemos medidas especiales.'),
('¿Cuánto tarda un ciclo?','Depende del material: 2 a 10 minutos en aluminio y latón, 3 a 15 en fundición y forja. Para una pieza completa se hacen al menos dos ciclos, uno por cara.'),
('¿Necesita aire comprimido?','No. La granalla la proyecta una turbina centrífuga con motor eléctrico.'),
('¿Se puede hacer a medida?','Sí. El diámetro del plato, la altura útil y la potencia se definen según tus piezas.'),
('¿Hacen el repuesto del plato?','Sí. Fabricamos y reponemos platos giratorios, también para equipos de otras marcas.')])}'''
out['mesa']=dict(title='Granalladora de mesa rotativa (plato giratorio) línea DIS',slug='granalladora-mesa-rotativa-plato-giratorio',content=mesa,
 ytitle='Granalladora de mesa rotativa (plato giratorio) línea DIS | Roca',
 ymeta='Granalladora de mesa rotativa (plato giratorio) línea DIS para piezas que no pueden golpearse. Platos de Ø660 a 2.000 mm, hasta 850 kg, 1 a 3 turbinas.',
 kw='granalladora de mesa rotativa',excerpt='Granalladora de mesa rotativa o plato giratorio para piezas planas, pesadas o delicadas que no pueden voltearse. Línea DIS con turbina propia.')
tubos=f'''<p>Roca Ingeniería fabrica <strong>granalladoras para tubos</strong> por turbina y por aire comprimido, para granallado <strong>exterior e interior</strong> de caños de acero. Las usan fabricantes de cañerías, estructuras y talleres de pintura que necesitan dejar el tubo limpio y con anclaje antes de pintar o revestir.</p>
<h2>Granalladora de tubos exterior por turbina</h2>
<p>El tubo pasa por dentro de la cabina <strong>girando y avanzando a la vez</strong>, impulsado por un transportador externo. Una turbina ubicada en el piso del gabinete proyecta la granalla hacia arriba, sobre el caño. Como el tubo gira mientras avanza, describe una hélice y recibe varias pasadas sobre toda su superficie.</p>
<p>El paso de esa hélice se regula desde el transportador: así se ajusta la velocidad de avance y la calidad de granallado según el diámetro del tubo.</p>
<h2>Ejemplo: equipo para tubos de 2" a 8"</h2>
{ul(['Cabina de granallado con bafles de entrada y salida.','Turbina T3 de 7,5 HP.','Transportadores de entrada y salida de 3 m para tubos de 2" a 8".',f"{a(P+'aspiradores-de-polvo-con-cartuchos-verticales/','Aspirador de polvo de cartuchos')} modelo 2CL de 5,5 HP.",'Tablero eléctrico de comando y potencia.','Sistema de placas encauzadoras y de rebote.'])}
<p>Producción aproximada, de grado de oxidación A a Sa 2½: <strong>0,8 m/min en tubo de 2"</strong> y <strong>0,4 m/min en tubo de 8"</strong>. Varía según el estado del tubo y el grado de limpieza pedido.</p>
<h2>Detalles constructivos</h2>
{ul(['Cuerpo de la cabina en chapa de 4,75 y 9,5 mm según la zona.','Interior protegido con placas antidesgaste, chapa y fundición en las zonas críticas.','Bafles de entrada y salida con cuchillas de goma de fácil recambio, para cada medida de caño.','Placas por familia de diámetros en las paredes de entrada y salida, que evitan el desgaste prematuro de los sellos.','Paneles móviles regulables que concentran el abrasivo sobre el tubo y aprovechan al máximo la granalla.','Puerta de inspección para mantenimiento.'])}
<h2>Granallado interior de tubos</h2>
<p>Para el interior del caño trabajamos con sistemas por aire comprimido o por turbina, según el diámetro y el largo. Contanos la medida y te proponemos la solución.</p>
<h2>Repuestos, transporte y abrasivo</h2>
<p>Fabricamos las piezas de desgaste de la turbina ({TURB}) y los {a(P+'rodillo-de-acero-cinta-transportadora/','rodillos')} y caminos de rodillos para el transporte de tubos. Para el proceso usamos {GRAN}. Si buscás granallar perfiles, vigas y chapas, mirá la {a(P+'granalladora-estructuras-metalicas/','granalladora para estructuras metálicas')}.</p>
<h2>Qué necesitamos para cotizar tu granalladora de tubos</h2>
{ul(['rango de diámetros y largos de tubo;','si el granallado es exterior, interior o ambos;','producción que necesitás (metros por hora o tubos por turno);','estado del tubo (cascarilla, óxido, pintura) y grado de limpieza pedido;','si buscás el equipo o el servicio de granallado.'])}
{wa('Hola, quiero cotizar una granalladora de tubos. Diámetros: ___ Largo: ___ Exterior/interior: ___ Producción: ___')}
{faq([('¿Cómo se granalla un tubo por fuera?','El tubo pasa por la cabina girando y avanzando; una turbina proyecta granalla desde abajo y, por el giro, toda la superficie recibe varias pasadas.'),
('¿Qué producción tiene?','Depende del diámetro y del estado del tubo. Como referencia, el equipo para 2" a 8" con turbina de 7,5 HP hace 0,8 m/min en 2" y 0,4 m/min en 8", de grado A a Sa 2½.'),
('¿Granallan también por dentro?','Sí, con sistemas por aire comprimido o por turbina según el diámetro y el largo del caño.'),
('¿Qué grado de limpieza se logra?','Sa 2½ es el habitual para pintura; el grado se ajusta con la velocidad de avance.'),
('¿Fabrican los repuestos?',f'Sí: {TURB}, además de las gomas de los bafles y las placas por diámetro.')])}'''
out['tubos']=dict(title='Granalladora de tubos exterior e interior',slug='granalladora-de-tubos',content=tubos,
 ytitle='Granalladora de tubos exterior e interior | Fabricante | Roca',
 ymeta='Granalladora para tubos y caños de acero, exterior por turbina e interior por aire o turbina. Tubo girando en hélice, Sa 2½. Repuestos propios. Cotizá por WhatsApp.',
 kw='granalladora de tubos',excerpt='Granalladora para tubos y caños de acero: exterior por turbina, con el tubo girando en hélice, e interior por aire comprimido o turbina.')
json.dump(out,open('nuevas.json','w'),ensure_ascii=False)
import re
for k,v in out.items(): print(k,len(re.sub('<[^>]+>',' ',v['content']).split()),len(v['ytitle']),len(v['ymeta']))
