"""Ronda 2 (2026-12-07 noche): cabinas, filtros de mangas, mangas filtrantes, tolvas y titulos de granalla.
Datos tomados de las cotizaciones tipo (SMB 00 COTIZACIONES TIPO DE MAQ: CAB AIRE COMPRIMIDO, ASPIRADORES, TOLVAS)
y de una cotizacion de filtro de mangas pulse jet de 2026. Sin nombres de clientes."""
import json, urllib.parse
U = 'https://rocaingenieria.com.ar'; P = U + '/producto/'; C = U + '/categoria-producto/'
def a(h, t): return f'<a href="{h}">{t}</a>'
def ul(i): return '<ul>\n' + '\n'.join(f'<li>{x}</li>' for x in i) + '\n</ul>'
def wa(t): return f'<p><a class="et_pb_button" href="https://wa.me/541139016625?text={urllib.parse.quote(t)}">Cotizar por WhatsApp</a></p>'
def faq(it): return '<h2>Preguntas frecuentes</h2>\n' + '\n'.join(f'<h3>{q}</h3>\n<p>{r}</p>' for q, r in it)
def tabla(cab, filas): return ('<div style="overflow-x:auto"><table>\n<thead><tr>' + ''.join(f'<th>{c}</th>' for c in cab) + '</tr></thead>\n<tbody>\n'
                              + '\n'.join('<tr>' + ''.join(f'<td>{c}</td>' for c in f) + '</tr>' for f in filas) + '\n</tbody></table></div>')
def rel(items): return '<h2>Productos relacionados</h2>\n' + ul([a(h, t) for h, t in items])
GRAN = a(U + '/granalla-de-acero/', 'granalla de acero')
out = {}

# ---------------- CABINAS (2569) ----------------
cab = f'''<p>Las <strong>cabinas de granallado y arenado</strong> de Roca Ingeniería, también llamadas <strong>blastinadoras</strong> o arenadoras de gabinete, son equipos cerrados donde el operario trabaja la pieza desde afuera, con los brazos dentro de guantes, mientras una boquilla de aire comprimido proyecta el abrasivo. El polvo queda adentro: un filtro de cartucho incorporado lo retiene y el abrasivo sano vuelve a usarse.</p>
<p>Las fabricamos en dos sistemas, <strong>a succión</strong> y <strong>a presión</strong>, con medidas útiles de 600 a 1.500 mm. Elegís el sistema según el trabajo y el tamaño según la pieza más grande que vas a meter.</p>
<h2>Succión o presión: cuál elegir</h2>
{tabla(['', 'Cabina a succión (S)', 'Cabina a presión (P)'], [
 ['Cómo impulsa el abrasivo', 'Una pistola con efecto venturi aspira el abrasivo desde la tolva de la cabina', 'Una tolva presurizada de 70 litros empuja el abrasivo por la manguera hasta la boquilla'],
 ['Para qué conviene', 'Limpieza de piezas chicas y medianas, terminaciones, grabados, recuperación de partes', 'Trabajos más pesados y de más producción: óxido, pintura vieja, anclaje con granalla de acero'],
 ['Abrasivos', 'Microesferas de vidrio, óxido de aluminio, abrasivos plásticos u orgánicos, granalla fina', 'Granalla de acero, óxido de aluminio y abrasivos minerales'],
 ['Consumo de aire a 7 bar', '1 m³/min', 'Alrededor de 1,5 m³/min con boquilla de 5 mm'],
 ['Comando', 'Pistola manual con válvula dosificadora', 'Pedalera, con salida automática'],
])}
<p>Una regla práctica: si el trabajo es de terminación o la pieza es delicada, alcanza con succión. Si tenés que sacar óxido o pintura en serie, o trabajar con granalla de acero, conviene presión.</p>
<h2>Modelos de cabinas a succión</h2>
<p>En el nombre del modelo, el número es la medida útil en milímetros y la letra el sistema: <strong>1000S</strong> es una cabina a succión de 1.000 × 1.000 × 1.000 mm útiles.</p>
{tabla(['Modelo', 'Medidas útiles (mm)', 'Medidas totales aprox. (mm)', 'Potencia', 'Aire a 7 bar'], [
 ['500S', '600 × 400 × 450', '—', '1 HP', '1 m³/min'],
 ['600S', '600 × 600 × 600', '650 × 1.260 × 1.850', '1 HP', '1 m³/min'],
 ['800S', '800 × 800 × 800', '850 × 1.260 × 1.850', '1 HP', '1 m³/min'],
 ['1000S', '1.000 × 1.000 × 1.000', '1.150 × 1.600 × 1.900', '1 HP', '1 m³/min'],
 ['1200S', '1.200 × 1.200 × 1.200', '1.350 × 1.600 × 1.900', '1 HP', '1 m³/min'],
 ['1500S', '1.500 × 1.500 × 1.500', '1.650 × 1.900 × 2.200', '1 HP', '1 m³/min'],
])}
<p>Las versiones <strong>CI</strong> (por ejemplo, 800S-CI) suman un ciclón intermedio entre la cabina y el filtro. Hace falta cuando se trabaja con abrasivos finos o ultrafinos: separa el polvo del abrasivo que todavía sirve, que vuelve a la cabina, y alarga la vida del cartucho.</p>
<h2>Modelos de cabinas a presión</h2>
<p>La cabina a presión usa el mismo gabinete que la de succión, con las patas prolongadas, una tarima para el operario y una tolva de granallado montada debajo.</p>
{tabla(['Modelo', 'Medidas útiles (mm)', 'Tolva de presión', 'Boquilla'], [
 ['600P', '600 × 600 × 600', '70 litros (300 kg de granalla de acero)', 'Carburo de tungsteno de 3, 4 o 5 mm'],
 ['800P', '800 × 800 × 800', '70 litros (300 kg de granalla de acero)', 'Carburo de tungsteno de 3, 4 o 5 mm'],
 ['1000P', '1.000 × 1.000 × 1.000', '70 litros (300 kg de granalla de acero)', 'Carburo de tungsteno de 3, 4 o 5 mm'],
 ['1200P', '1.200 × 1.200 × 1.200', '70 litros (300 kg de granalla de acero)', 'Carburo de tungsteno de 3, 4 o 5 mm'],
 ['1500P', '1.500 × 1.500 × 1.000', '70 litros (300 kg de granalla de acero)', 'Carburo de tungsteno de 3, 4 o 5 mm'],
])}
<p>Para óxido de aluminio conviene la boquilla de carburo de boro, que resiste más el desgaste.</p>
<p>La tolva es <strong>desmontable</strong>: soltando una brida se saca en pocos minutos y se usa afuera, como una {a(P + 'tolva-250/', 'tolva de granallado')} portátil. Sin la tolva y con una {a(P + 'valvula-dosificadora/', 'válvula dosificadora')}, la cabina vuelve a trabajar a succión.</p>
<h2>Convertir una blastinadora de succión a presión</h2>
<p>Si ya tenés una cabina a succión y te quedó chica de producción, se puede convertir a presión: se corta la tolva colectora, se agrega una brida de adaptación y se monta debajo una tolva TG 70 con sus válvulas de comando y boquilla de 5 mm. Mandanos fotos y medidas de tu equipo y te decimos si se puede.</p>
<h2>Qué incluye cada cabina</h2>
{ul([
 'Gabinete de chapa de acero de 3 a 5 mm de espesor, con revestimiento de goma.',
 'Puerta de una sola pieza con dos puntos de cierre, para que no se escape abrasivo.',
 'Visor de vidrio de gran superficie y luminaria interna.',
 f"{a(P + 'guantes-para-granallado-latex/', 'Guantes con mangas')} de servicio pesado.",
 'Parrilla de apoyo de acero SAE 1070.',
 f"Aspirador incorporado con un {a(P + 'cartucho-filtrante-polvo-y-humo/', 'cartucho filtrante')} que retiene partículas de hasta 1 micrón con 99 % de eficiencia. La cabina no emite polvo.",
 'Limpieza del cartucho por soplado de aire comprimido, con pulsador o con controlador automático.',
 'Pintura poliuretánica en dos manos.',
])}
<p>El diseño integra el filtro y la recuperación en el mismo equipo. Ocupa mucho menos lugar en planta que los modelos viejos de ciclón y bolsa, y se instala sin capacitación especial: alcanza con conectar el aire comprimido y la energía.</p>
<h2>Opcionales</h2>
{ul([
 'Ciclón intermedio para abrasivos finos.',
 'Mesa de carga y rieles interiores para piezas pesadas.',
 'Carro porta piezas para entrar y sacar la pieza de la cabina.',
 'Dispositivos para granallar piezas a granel.',
 'Dispositivos para granallado localizado, como shot peening.',
])}
<h2>Qué se hace en una cabina de granallado</h2>
<p>Recuperación de partes, limpieza de moldes y matrices, turbos y piezas de motor, grabados y terminaciones decorativas, rebabado y preparación de superficies para pintar. Sirve para acero, acero inoxidable, aluminio, bronce, plásticos y cerámicas, con el abrasivo adecuado para cada material.</p>
<p>Si la pieza no entra en una cabina, el paso siguiente es un {a(P + 'cuartos-de-granallado-y-arenado/', 'cuarto de granallado')}, donde el operario trabaja adentro con equipo de protección.</p>
<h2>Abrasivo y repuestos</h2>
<p>Vendemos {GRAN} esférica y angular en stock y {a(P + 'abrasivo-mineral-garnet-arenado/', 'garnet')}. También fabricamos y reponemos las piezas de desgaste: {a(P + 'acople-de-boquilla/', 'acoples de boquilla')}, {a(P + 'valvula-dosificadora/', 'válvulas dosificadoras')}, {a(P + 'guantes-para-granallado-latex/', 'guantes')} y {a(P + 'cartucho-filtrante-polvo-y-humo/', 'cartuchos')}.</p>
<h2>Qué necesitamos para cotizar tu cabina</h2>
{ul(['qué piezas vas a granallar, con fotos y la medida de la más grande;', 'qué querés lograr: limpieza, sacar óxido o pintura, anclaje, terminación;', 'qué abrasivo usás o pensás usar;', 'cuánto aire comprimido tenés disponible;', 'si la querés a succión, a presión o te asesoramos.'])}
{wa('Hola, quiero cotizar una cabina de granallado. Pieza más grande: ___ Trabajo: ___ Abrasivo: ___ Succión o presión: ___')}
{faq([
 ('¿Qué es una blastinadora?', 'Es el nombre que se usa en Argentina para la cabina de arenado o granallado: un gabinete cerrado con guantes y visor donde se proyecta abrasivo con aire comprimido sobre la pieza, sin que salga polvo.'),
 ('¿Conviene una cabina a succión o a presión?', 'A succión para piezas chicas y medianas, terminaciones y abrasivos livianos, con menor consumo de aire. A presión para trabajos pesados y de más producción, como sacar óxido o pintura con granalla de acero.'),
 ('¿Cuánto aire comprimido necesita una cabina de granallado?', 'Las cabinas a succión consumen 1 m³/min a 7 bar. Las de presión, alrededor de 1,5 m³/min a 7 bar con boquilla de 5 mm.'),
 ('¿Qué medidas de cabina fabrican?', 'De 600 × 400 × 450 mm útiles (modelo 500S) hasta 1.500 × 1.500 × 1.500 mm (1500S). Las cabinas a presión van de 600 a 1.500 mm.'),
 ('¿La cabina larga polvo?', 'No. Tiene un aspirador incorporado con cartucho filtrante que retiene partículas de hasta 1 micrón con 99 % de eficiencia.'),
 ('¿Qué abrasivo puedo usar?', 'Granalla de acero esférica o angular, óxido de aluminio, microesferas de vidrio, abrasivos plásticos u orgánicos y garnet. No recomendamos arena por el riesgo para la salud del operario.'),
 ('¿Se puede pasar una cabina de succión a presión?', 'Sí. Se adapta la tolva colectora y se monta una tolva de presión TG 70 con su boquilla. A la inversa, sacando la tolva y agregando una válvula dosificadora, una cabina a presión trabaja a succión.'),
])}
{rel([(P + 'tolva-250/', 'Tolvas de granallado y arenado'), (P + 'cuartos-de-granallado-y-arenado/', 'Cuartos de granallado'),
      (P + 'guantes-para-granallado-latex/', 'Guantes para cabina de granallado'), (P + 'acople-de-boquilla/', 'Acople de boquilla'),
      (P + 'valvula-dosificadora/', 'Válvula dosificadora de abrasivo'), (P + 'cartucho-filtrante-polvo-y-humo/', 'Cartuchos filtrantes'),
      (C + 'repuestos/repuestos-cabinas-aire-comprimido/', 'Repuestos para cabinas de aire comprimido'),
      (C + 'granalladoras/aire-comprimido/', 'Granalladoras por aire comprimido'), (C + 'granalladoras/', 'Guía: tipos de granalladoras y cómo elegir')])}'''
out['2569'] = dict(content=cab, title='Cabinas de granallado y arenado (blastinadoras)',
    ytitle='Cabinas de granallado y arenado: succión y presión | Roca',
    ymeta='Cabinas de granallado y arenado (blastinadoras) a succión y a presión, de 600 a 1.500 mm útiles, con filtro de cartucho sin polvo. Fabricación propia.',
    kw='cabina de granallado',
    excerpt='Cabinas de granallado y arenado (blastinadoras) a succión y a presión, con medidas útiles de 600 a 1.500 mm y filtro de cartucho incorporado: el polvo no sale del equipo.')

# ---------------- FILTROS DE MANGAS (26471) ----------------
fm = f'''<p>Fabricamos <strong>filtros de mangas industriales</strong> (colectores de polvo de mangas) en dos líneas: equipos <strong>a medida con limpieza por pulsos de aire comprimido</strong> (pulse jet), para procesos continuos con mucho polvo, y la <strong>línea M de sacudido mecánico</strong>, pensada para granalladoras y equipos que no tienen aire comprimido disponible.</p>
<h2>Cómo funciona un filtro de mangas</h2>
<p>El aire con polvo entra por la cámara inferior. Ahí se expande y las partículas más gruesas caen a la tolva. El polvo fino queda retenido sobre la cara exterior de las mangas, y el aire limpio atraviesa la tela, sube por el interior de cada manga y sale por la cámara superior.</p>
<p>Con el uso, sobre las mangas se forma una capa de polvo que hay que desprender para que el equipo siga aspirando. Según cómo se hace esa limpieza, hay dos tipos de filtro.</p>
<h2>Filtros de mangas pulse jet, a medida</h2>
<p>Un secuenciador sopla cada fila de mangas con un pulso de aire comprimido de adentro hacia afuera. La capa de polvo se desprende y cae a la tolva, de donde la saca una válvula rotativa. Como la limpieza se hace mientras el equipo trabaja, la pérdida de carga se mantiene estable y <strong>no hay que parar para limpiar</strong>.</p>
<p>Cada equipo se calcula para el proceso. Por ejemplo, uno de los últimos filtros que diseñamos, para polvo de harina, tiene:</p>
{ul(['54 mangas de poliéster antiestático de 200 mm de ancho plano y 2.500 mm de largo, en una grilla de 9 × 6, con jaulas interiores de acero;',
     '54 m² de tela filtrante para 50 m³/min de aire: una relación aire/tela de 0,93 m/min;',
     'ventilador centrífugo de 12,5 HP;',
     'limpieza por pulsos con válvulas de diafragma y electroválvulas, con 1,2 m³/min de aire comprimido a 7 kg/cm²;',
     'tolva con válvula rotativa de descarga;',
     'tablero con PLC, con tiempos de pulso y de pausa regulables;',
     'paneles de venteo y válvula antirretorno de explosión en la entrada, porque la harina es un polvo combustible.'])}
<p>El cuerpo es de chapa de acero soldada y sellada, con pintura epoxi. Las mangas se cambian desde arriba, por las puertas de la cámara de aire limpio. Si el proceso necesita acero inoxidable, consultanos.</p>
<h2>Línea M: filtros de mangas de sacudido mecánico</h2>
<p>Las mangas se limpian con un sacudidor a motor, sin aire comprimido. Es el filtro que usamos en granalladoras: el número del modelo es la cantidad de mangas.</p>
{tabla(['Modelo', 'Mangas', 'Superficie filtrante', 'Caudal de aire', 'Ventilador'], [
 ['36M', '36', '30 m²', '40 m³/min', '4 HP'],
 ['49M', '49', '40 m²', '75 m³/min', '7,5 HP'],
 ['64M', '64', '52 m²', '75 m³/min', '7,5 HP'],
 ['147M', '147', '120 m²', '200 m³/min', '20 HP'],
])}
{ul(['Mangas de poliéster punzonado no tejido.',
     'Retención de partículas de 1 micrón con 99,9 % de eficiencia.',
     'Ventilador de palas rectas, de alta presión.',
     'Descarga del polvo a una bolsa hermética, para que la zona quede limpia.',
     'Puertas al frente para cambiar las mangas desde afuera.',
     'Silenciador del ventilador, opcional.'])}
<p>La limpieza se hace durante las pausas del trabajo y es una operación corta.</p>
<h2>Pulse jet o sacudido mecánico</h2>
{ul(['<strong>Pulse jet:</strong> para trabajo continuo y cargas de polvo altas. Necesita aire comprimido seco y limpio.',
     '<strong>Sacudido mecánico:</strong> más simple y sin consumo de aire comprimido. Conviene cuando el equipo tiene pausas, como en el granallado.'])}
<h2>Ciclón antes del filtro</h2>
<p>Con abrasivos muy finos, o cuando el proceso genera mucho polvo, conviene poner un {a(P + 'ciclones-separadores-aspiracion-industrial/', 'ciclón separador')} antes del filtro. En nuestros equipos de granallado, con ciclón intermedio el filtro recibe un 60 % menos de polvo, y las mangas duran más.</p>
<p>Si a la salida del filtro necesitás todavía más retención, se agrega un {a(P + 'filtro-multibolsa/', 'filtro multibolsa')} de seguridad.</p>
<h2>¿Mangas o cartuchos?</h2>
<p>Las mangas toleran mejor las cargas altas de polvo y los caudales grandes. Los cartuchos dan mucha superficie filtrante en poco espacio y son la opción para equipos compactos. También fabricamos colectores de cartuchos: la {a(P + 'aspiradores-polv-cartuchos-filtrantes/', 'línea CA de cartuchos inclinados')} y la {a(P + 'aspiradores-de-polvo-con-cartuchos-verticales/', 'línea CL de cartuchos verticales')}.</p>
<h2>Mangas de repuesto</h2>
<p>Fabricamos {a(P + 'mangas-filtrantes/', 'mangas filtrantes')} de repuesto a medida, para nuestros equipos y para el tuyo: pasanos el diámetro o ancho plano, el largo y el tipo de boca.</p>
<h2>Qué necesitamos para cotizar tu filtro de mangas</h2>
{ul(['qué polvo hay que filtrar y de qué proceso sale;', 'el caudal de aire, o qué máquinas o puntos hay que aspirar;', 'temperatura y humedad del aire;', 'si el polvo es combustible;', 'si tenés aire comprimido disponible;', 'el espacio que tenés para el equipo.'])}
{wa('Hola, quiero cotizar un filtro de mangas. Polvo: ___ Caudal o máquinas a aspirar: ___ Aire comprimido: sí/no')}
{faq([
 ('¿Qué es un filtro de mangas?', 'Es un colector de polvo donde el aire pasa a través de mangas de tela que retienen las partículas. El polvo se desprende de las mangas por pulsos de aire comprimido o por sacudido mecánico y se descarga por una tolva.'),
 ('¿Qué diferencia hay entre pulse jet y sacudido mecánico?', 'El pulse jet limpia las mangas con pulsos de aire comprimido mientras el equipo trabaja, sin parar. El sacudido mecánico las limpia con un motor durante las pausas y no consume aire comprimido.'),
 ('¿Cómo se dimensiona un filtro de mangas?', 'Por el caudal de aire y la relación aire/tela, que depende del polvo. Por ejemplo, un filtro de 54 m² de tela para 50 m³/min trabaja con 0,93 m/min. Con el caudal y el tipo de polvo te calculamos el equipo.'),
 ('¿Qué eficiencia tiene?', 'Nuestros filtros de mangas retienen partículas de 1 micrón con 99,9 % de eficiencia.'),
 ('¿Sirve para polvos combustibles?', 'Sí. Para polvos como harinas se agregan paneles de venteo antiexplosión y una válvula antirretorno en la entrada.'),
 ('¿Fabrican las mangas de repuesto?', 'Sí. Hacemos mangas filtrantes a medida, también para filtros de otros fabricantes.'),
])}
{rel([(P + 'mangas-filtrantes/', 'Mangas filtrantes de repuesto'), (P + 'ciclones-separadores-aspiracion-industrial/', 'Ciclones separadores'),
      (P + 'filtro-multibolsa/', 'Filtro multibolsa'), (P + 'cartucho-filtrante-polvo-y-humo/', 'Cartuchos filtrantes'),
      (P + 'aspiradores-polv-cartuchos-filtrantes/', 'Aspiradores de cartuchos inclinados CA'), (P + 'aspiradores-de-polvo-con-cartuchos-verticales/', 'Aspiradores de cartuchos verticales CL'),
      (C + 'repuestos/repuestos-aspiradores-colectores-polvo/', 'Repuestos para aspiradores y colectores de polvo'), (C + 'aspiradores-industriales/', 'Aspiradores industriales')])}'''
out['26471'] = dict(content=fm, title='Filtros de mangas industriales',
    ytitle='Filtros de mangas industriales: pulse jet y sacudido | Roca',
    ymeta='Fabricamos filtros de mangas a medida con limpieza por pulsos (pulse jet) y la línea M de sacudido mecánico, de 30 a 120 m² y 40 a 200 m³/min.',
    kw='filtro de mangas',
    excerpt='Filtros de mangas industriales de fabricación propia: a medida con limpieza por pulsos de aire comprimido (pulse jet) o línea M de sacudido mecánico, de 30 a 120 m² de tela.')

# ---------------- MANGAS FILTRANTES (25750) ----------------
mf = f'''<p>Fabricamos <strong>mangas filtrantes de repuesto a medida</strong> para {a(P + 'aspirador-de-manga/', 'filtros de mangas')} y colectores de polvo, nuestros y de otros fabricantes. Las hacemos con el material, el gramaje y la boca que necesita tu equipo.</p>
<h2>Materiales</h2>
{ul(['<strong>Poliéster punzonado no tejido:</strong> el que usamos en los filtros de la línea M para granalladoras. Retiene partículas de 1 micrón con 99,9 % de eficiencia.',
     '<strong>Poliéster antiestático de 450 g/m²:</strong> para filtros pulse jet y para polvos combustibles, como harinas.',
     '<strong>Poliéster de 300 g/m² con gaseado interior</strong> (superficie chamuscada, para que el polvo se desprenda mejor), con opción de descarga a tierra.'])}
<h2>Tipos de boca</h2>
{ul(['<strong>Tipo snap:</strong> la boca tiene una banda de encastre que la fija a la placa porta-mangas sin abrazaderas. Es la habitual en filtros pulse jet.',
     '<strong>Con cordón de goma:</strong> por ejemplo, cordón de Ø15 mm cosido en la boca.',
     '<strong>Con doblez para abrazadera:</strong> por ejemplo, doblez de 25 mm en el lado abierto.'])}
<h2>Medidas</h2>
<p>Cada manga se hace a la medida del equipo. Dos ejemplos de mangas que fabricamos:</p>
{ul(['Ø125 mm × 1.950 mm de largo, con doblez de 25 mm en el lado abierto.',
     '200 mm de ancho plano × 2.500 mm de largo, tipo snap: 1 m² de tela por manga.'])}
<p>En los filtros pulse jet las mangas trabajan con una jaula interior de acero que las mantiene abiertas. Si necesitás jaulas nuevas, consultanos junto con las mangas.</p>
<h2>Cuándo cambiar las mangas</h2>
<p>Las señales de que hay que revisarlas son polvo visible a la salida del ventilador, pérdida de aspiración en los puntos de captación o mangas rotas o endurecidas. Conviene cambiar el juego completo y no manga por manga, para que todas trabajen parejo.</p>
<p>Un {a(P + 'ciclones-separadores-aspiracion-industrial/', 'ciclón separador')} antes del filtro reduce la carga de polvo sobre las mangas y alarga su vida útil.</p>
<h2>Qué necesitamos para cotizarte</h2>
{ul(['diámetro (o ancho plano) y largo de la manga;', 'tipo de boca y de fondo;', 'material o gramaje actual, si lo sabés;', 'cantidad;', 'qué polvo filtra y a qué temperatura;', 'una foto de la manga vieja y de la placa porta-mangas.'])}
{wa('Hola, quiero cotizar mangas filtrantes. Diámetro o ancho plano: ___ Largo: ___ Boca: ___ Cantidad: ___')}
{faq([
 ('¿Fabrican mangas filtrantes a medida?', 'Sí. Las hacemos con el diámetro o ancho plano, el largo, el material y el tipo de boca que necesita tu filtro.'),
 ('¿De qué material son las mangas filtrantes?', 'Trabajamos poliéster punzonado no tejido, poliéster antiestático de 450 g/m² y poliéster de 300 g/m² con gaseado interior. Elegimos según el polvo y el tipo de limpieza del filtro.'),
 ('¿Sirven para filtros de otras marcas?', 'Sí. Con las medidas, el tipo de boca y una foto de la manga actual te la fabricamos.'),
 ('¿Qué es una manga tipo snap?', 'Es una manga con una banda de encastre en la boca que la fija a la placa porta-mangas sin abrazaderas. Se usa en filtros con limpieza por pulsos.'),
 ('¿Cada cuánto se cambian?', 'Depende del polvo, de las horas de trabajo y de la limpieza. Hay que cambiarlas cuando aparece polvo a la salida del filtro, cae la aspiración o las mangas están rotas o endurecidas.'),
])}
{rel([(P + 'aspirador-de-manga/', 'Filtros de mangas industriales'), (P + 'ciclones-separadores-aspiracion-industrial/', 'Ciclones separadores'),
      (P + 'filtro-multibolsa/', 'Filtro multibolsa'), (P + 'cartucho-filtrante-polvo-y-humo/', 'Cartuchos filtrantes'),
      (C + 'repuestos/repuestos-aspiradores-colectores-polvo/', 'Repuestos para aspiradores y colectores de polvo')])}'''
out['25750'] = dict(content=mf, title='Mangas filtrantes',
    ytitle='Mangas filtrantes de repuesto a medida | Roca Ingeniería',
    ymeta='Mangas filtrantes a medida para filtros de mangas: poliéster punzonado, antiestático o con gaseado, boca snap o con cordón. Cotizá con tus medidas.',
    kw='mangas filtrantes',
    excerpt='Mangas filtrantes de repuesto a medida para filtros de mangas y colectores de polvo: poliéster punzonado, antiestático o con gaseado, boca snap, con cordón o con doblez.')

# ---------------- TOLVAS (2570) ----------------
tv = f'''<p>Las <strong>tolvas de granallado y arenado</strong> de Roca Ingeniería son equipos portátiles a presión: un tanque con abrasivo que se presuriza con aire comprimido y lo empuja por una manguera hasta la boquilla. Se usan al aire libre y en obra, dentro de un {a(P + 'cuartos-de-granallado-y-arenado/', 'cuarto de granallado')} o montadas en una {a(P + 'cabinas-por-succion/', 'cabina a presión')}. Proyectan cualquier abrasivo: {GRAN}, minerales como el {a(P + 'abrasivo-mineral-garnet-arenado/', 'garnet')} o vegetales.</p>
<h2>Modelos</h2>
<p>El número del modelo es la capacidad en litros.</p>
{tabla(['Modelo', 'Capacidad', 'Granalla de acero', 'Arena'], [
 ['TG 35', '35 litros', '140 kg', '—'],
 ['TG 70', '70 litros', '300 kg', '120 kg'],
 ['TG 150', '150 litros', '600 kg', '240 kg'],
 ['TG 200', '200 litros', '800 kg', '320 kg'],
 ['TG 250', '225 litros', '900 kg', '360 kg'],
 ['TG 350', '350 litros', '1.400 kg', '490 kg'],
])}
<p>Como referencia de consumo, una TG 350 con boquilla de 8 mm usa 4 m³/min de aire comprimido a 6 kg/cm². El compresor se elige según el diámetro de la boquilla.</p>
<h2>Qué incluye</h2>
{ul([f"Comando a distancia con {a(P + 'gatillo-de-accion-neumatica-dead-men/', 'gatillo hombre muerto (dead man)')}: si el operario suelta el gatillo, se corta el abrasivo.",
     f"{a(P + 'acople-de-boquilla/', 'Boquilla')} venturi largo con núcleo de carburo de boro y protección de aluminio o nylon. Diámetros de garganta de 3, 5, 6, 8, 10 y 13 mm.",
     'Manguera para abrasivos de 1" de diámetro interior y 38 mm exterior, en tramos de 10, 15 o 25 m, con acoples de media vuelta y traba de seguridad.',
     f"{a(P + 'valvula-dosificadora/', 'Válvula dosificadora')} que regula la mezcla de abrasivo y aire.",
     'Tramo pinch independiente de la manguera de trabajo.',
     'Despresurización automática al dejar de granallar, según el modelo.'])}
<h2>Tolva con recuperación de abrasivo</h2>
<p>Para trabajar sin polución también hacemos la versión con recuperación: la boquilla tiene cepillos de hermeticidad que se apoyan sobre la superficie y un venturi aspira el abrasivo y el polvo hacia un ciclón y un filtro de cartucho. El abrasivo sano vuelve a la tolva. Si se desmontan el ciclón y la boquilla de recuperación, funciona como una tolva común.</p>
<h2>Repuestos para tolvas</h2>
<p>Reponemos las piezas de desgaste: {a(P + 'oring-de-tolva/', 'o-ring de tolva')}, {a(P + 'valvula-dosificadora/', 'válvula dosificadora')}, {a(P + 'acople-de-boquilla/', 'acoples de boquilla')} y {a(P + 'gatillo-de-accion-neumatica-dead-men/', 'gatillos dead man')}.</p>
<h2>Qué necesitamos para cotizar tu tolva</h2>
{ul(['qué vas a granallar o arenar, y dónde (obra, cuarto, cabina);', 'qué abrasivo vas a usar;', 'cuánto aire comprimido tenés (caudal y presión del compresor);', 'qué largo de manguera necesitás.'])}
{wa('Hola, quiero cotizar una tolva de granallado. Trabajo: ___ Abrasivo: ___ Compresor: ___ Largo de manguera: ___')}
{faq([
 ('¿Qué es una tolva de granallado?', 'Es un tanque a presión con abrasivo que, con aire comprimido, lo empuja por una manguera hasta la boquilla. Es el equipo básico para granallar o arenar en obra o dentro de un cuarto.'),
 ('¿Qué capacidades fabrican?', 'De 35 a 350 litros: TG 35, TG 70, TG 150, TG 200, TG 250 (225 litros) y TG 350. Una TG 350 carga hasta 1.400 kg de granalla de acero.'),
 ('¿Qué compresor necesito?', 'Depende de la boquilla. Como referencia, una TG 350 con boquilla de 8 mm consume 4 m³/min a 6 kg/cm².'),
 ('¿Qué es el sistema hombre muerto?', 'Es un gatillo neumático en el extremo de la manguera: si el operario lo suelta, se corta el paso de abrasivo. Es una medida de seguridad.'),
 ('¿Sirve para arena y para granalla?', 'Sí. Proyecta abrasivos minerales, vegetales y metálicos, como granalla de acero.'),
])}
{rel([(P + 'oring-de-tolva/', 'O-ring de tolva'), (P + 'valvula-dosificadora/', 'Válvula dosificadora de abrasivo'),
      (P + 'acople-de-boquilla/', 'Acople de boquilla'), (P + 'gatillo-de-accion-neumatica-dead-men/', 'Gatillo dead man'),
      (P + 'cuartos-de-granallado-y-arenado/', 'Cuartos de granallado'), (P + 'cabinas-por-succion/', 'Cabinas de granallado y arenado'),
      (P + 'abrasivo-mineral-garnet-arenado/', 'Abrasivo garnet'), (C + 'repuestos/repuestos-tolvas-granallado/', 'Repuestos para tolvas de granallado'),
      (C + 'granalladoras/', 'Guía: tipos de granalladoras y cómo elegir')])}'''
out['2570'] = dict(content=tv, title='Tolvas de granallado y arenado',
    ytitle='Tolvas de granallado y arenado de 35 a 350 litros | Roca',
    ymeta='Tolvas de granallado y arenado a presión de 35 a 350 litros, con comando hombre muerto y boquilla de carburo de boro. Para obra, cuartos y cabinas.',
    kw='tolva de granallado',
    excerpt='Tolvas de granallado y arenado a presión de 35 a 350 litros, con comando hombre muerto, boquilla de carburo de boro y mangueras de 10 a 25 m.')

# ---------------- GRANALLA: solo titulos (la guia /granalla-de-acero/ queda como pagina principal) ----------------
out['25760'] = dict(title='Granalla de Acero Esférica (Steel Shot)',
    ytitle='Granalla esférica de acero (steel shot) S-110 a S-660 | USD 1,35/kg',
    kw='granalla esférica')
out['26714'] = dict(title='Granalla de Acero Angular (Steel Grit)',
    ytitle='Granalla angular de acero (steel grit) G-16 a G-120 | USD 1,35/kg',
    kw='granalla angular')

# ---------------- CATEGORIA 65 (Manga): descripcion ----------------
out['cat65'] = dict(desc=f'''<h2>Filtros de mangas de fabricación propia</h2>
<p>En Roca Ingeniería diseñamos y fabricamos filtros de mangas para captar el polvo de granalladoras, fundiciones, molienda y otros procesos con polvo seco. Hacemos dos líneas:</p>
{ul(['<strong>Filtros pulse jet a medida:</strong> limpieza por pulsos de aire comprimido mientras el equipo trabaja, tolva con válvula rotativa y tablero con PLC. Para polvos combustibles, con paneles de venteo y válvula antirretorno.',
     '<strong>Línea M de sacudido mecánico:</strong> de 36 a 147 mangas, 30 a 120 m² de tela y 40 a 200 m³/min, sin consumo de aire comprimido. Es la que usamos en granalladoras.'])}
<p>Todos retienen partículas de 1 micrón con 99,9 % de eficiencia. Para cargas altas de polvo se complementan con un {a(P + 'ciclones-separadores-aspiracion-industrial/', 'ciclón separador')} antes del filtro.</p>
<p>Mirá los modelos, cómo elegir entre pulse jet y sacudido y qué necesitamos para cotizar en {a(P + 'aspirador-de-manga/', 'filtros de mangas industriales')}. También fabricamos {a(P + 'mangas-filtrantes/', 'mangas filtrantes de repuesto')} a medida y colectores de {a(C + 'aspiradores-industriales/cartucho/', 'cartuchos')}.</p>
{wa('Hola, quiero cotizar un filtro de mangas. Polvo: ___ Caudal o máquinas a aspirar: ___')}''')

for k, v in out.items():
    if k.startswith('cat'): continue
    if 'ymeta' in v: assert 110 <= len(v['ymeta']) <= 160, (k, len(v['ymeta']))
    assert len(v['ytitle']) <= 70, (k, len(v['ytitle']))
json.dump(out, open('ronda2.json', 'w'), ensure_ascii=False)
print({k: (len(v.get('content', '')), len(v.get('ytitle','')), len(v.get('ymeta', ''))) for k, v in out.items()})
