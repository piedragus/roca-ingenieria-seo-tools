# Reemplazos de léxico argentino, por post. Cada par (viejo, nuevo) debe aparecer al menos una vez.
NOR = "Noria – elevador a cangilones"
C = {}  # contenido
M = {}  # campos: post_title, post_excerpt, _yoast_*
A = {}  # alt de imágenes: id -> nuevo alt

# ---------- HUB 26546
C[26546] = [
 ('Cinta transportadora en artesa para granel</a>:</strong> estaciones de rodillos en trío que dan forma de canal a la banda',
  'Cinta transportadora para granel con rodillos en trío</a>:</strong> estaciones de tres rodillos (trío) que dan forma de canal a la banda'),
 ('Cinta con tacos o chevron para pendientes</a>:</strong> para subir material con más inclinación que una banda lisa.',
  'Cinta transportadora con banda chevronada o con tacos</a>:</strong> para subir material con más inclinación que una banda lisa.'),
 ('>Sinfín transportador a medida</a>, para granel en tramos cerrados.', '>Rosca transportadora (sinfín)</a>, para granel en tramos cerrados.'),
 ('>Elevador de cangilones (noria)</a>, para subir material en vertical.', '>'+NOR+'</a>, para subir material en vertical.'),
 ('>Monorriel aéreo transportador de ganchos</a>, para mover piezas colgadas', '>Transportador aéreo de ganchos (monorriel)</a>, para mover piezas colgadas'),
 ('>Rodillos de acero</a> para estaciones de carga y retorno.', '>Rodillos (rolos) de acero</a> para estaciones de carga y retorno.'),
 ('cuando el transporte a granel se resuelve mejor con un sinfín que con una cinta.', 'cuando el transporte a granel se resuelve mejor con una rosca transportadora que con una cinta.'),
 ('se usa banda con tacos o un elevador de cangilones.', 'se usa banda chevronada o con tacos, o una noria (elevador a cangilones).'),
 ('Fabricamos rodillos, cangilones, sinfines y otras piezas', 'Fabricamos rodillos, cangilones, roscas transportadoras y otras piezas'),
]

# ---------- PLANA 27017
C[27017] = [
 ('una banda de goma que corre sobre una cama o sobre rodillos, tirada por un <strong>rolo motriz</strong> en un extremo y tensada por un <strong>rolo de cola</strong> (tensor) en el otro.',
  'una banda de goma que corre sobre una cama o sobre rodillos (rolos), tirada por un <strong>tambor motriz</strong> en un extremo y tensada en el otro por un <strong>tambor de cola</strong>, que hace de tambor tensor.'),
 ('cuando no hace falta formar artesa.', 'cuando no hace falta formar el canal con rodillos en trío.'),
 ('conviene la <a href="https://rocaingenieria.com.ar/producto/cinta-transportadora-en-artesa/">cinta en artesa</a>',
  'conviene la <a href="https://rocaingenieria.com.ar/producto/cinta-transportadora-en-artesa/">cinta con rodillos en trío</a>'),
 ('>cinta con tacos o chevron</a>', '>cinta con banda chevronada o con tacos</a>'),
 ('<li><strong>Rolo motriz</strong> con motorreductor y <strong>rolo de cola</strong> con tensor para ajustar la banda.</li>',
  '<li><strong>Tambor motriz</strong> con motorreductor y <strong>tambor de cola</strong> con tensado por tornillo o por contrapeso para ajustar la banda.</li>'),
 ('Los rolos y rodillos los fabricamos nosotros', 'Los tambores y rodillos los fabricamos nosotros'),
 ('Para pendientes mayores se usa banda con tacos o chevron.', 'Para pendientes mayores se usa banda chevronada o con tacos.'),
 ('Sí: rolos y rodillos según la pieza original', 'Sí: tambores y rodillos según la pieza original'),
]
M[27017] = {
 'post_excerpt': ('rolo motriz y rolo de cola', 'tambor motriz y tambor de cola'),
 '_yoast_wpseo_metadesc': ('rolo motriz y rolo de cola', 'tambor motriz y tambor de cola'),
}

# ---------- ARTESA -> TRÍO 27018
C[27018] = [
 ('La <strong>cinta transportadora en artesa</strong> lleva la banda apoyada sobre <strong>estaciones de rodillos en trío</strong> (o dúo en bandas angostas), que la doblan en forma de canal.',
  'La <strong>cinta transportadora para granel con rodillos en trío</strong> lleva la banda apoyada sobre <strong>estaciones de tres rodillos (trío)</strong> (o dúo en bandas angostas), que la doblan en forma de canal.'),
 ('<h2>Cuándo conviene la artesa</h2>', '<h2>Cuándo conviene la cinta con rodillos en trío</h2>'),
 ('se usa banda con <a href="https://rocaingenieria.com.ar/producto/cinta-transportadora-con-tacos-chevron/">tacos o chevron</a>, y si tiene que subir en vertical, un <a href="https://rocaingenieria.com.ar/producto/elevador-de-cangilones-noria/">elevador de cangilones</a>.',
  'se usa una <a href="https://rocaingenieria.com.ar/producto/cinta-transportadora-con-tacos-chevron/">banda chevronada o con tacos</a>, y si tiene que subir en vertical, una <a href="https://rocaingenieria.com.ar/producto/elevador-de-cangilones-noria/">noria (elevador a cangilones)</a>.'),
 ('<li><strong>Rodillos de retorno</strong> y <a', '<li><strong>Rodillos (rolos) de retorno</strong> y <a'),
 ('<li><strong>Rolo motriz</strong> con motorreductor y rolo de cola con tensor.</li>',
  '<li><strong>Tambor motriz</strong> con motorreductor y tambor de cola con tensado por tornillo o por contrapeso.</li>'),
 ('<li><strong>Tolva de carga</strong> y faldones de goma para que', '<li><strong>Tolva de carga</strong> y guarderas (faldones) de goma para que'),
 ('<li><strong>Raspador</strong> en la descarga', '<li><strong>Raspador de banda</strong> en la descarga'),
 ('El ancho de banda, el ángulo de las estaciones y la velocidad', 'El ancho de banda, el ángulo de las estaciones (trío a 20°, 35° o 45°) y la velocidad'),
 ('Por eso cada cinta en artesa se calcula para tu proceso.', 'Por eso cada cinta con rodillos en trío se calcula para tu proceso.'),
 ('Cinta%20transportadora%20en%20artesa.', 'Cinta%20transportadora%20con%20rodillos%20en%20tr%C3%ADo.'),
 ('<h3>¿Por qué trío y no plana?</h3><p>Las tres rodillos inclinados forman el canal',
  '<h3>¿Por qué rodillos en trío y no plana?</h3><p>Los tres rodillos de la estación, con los laterales inclinados, forman el canal'),
]
M[27018] = {
 'post_title': ('Cinta transportadora en artesa para materiales a granel', 'Cinta transportadora para granel con rodillos en trío'),
 'post_excerpt': ('Cinta transportadora en artesa, con estaciones de rodillos dúo o trío', 'Cinta transportadora para granel con estaciones de tres rodillos (trío), o dúo en bandas angostas,'),
 '_yoast_wpseo_title': ('Cinta transportadora en artesa para granel a medida | Roca', 'Cinta transportadora para granel con rodillos en trío | Roca'),
 '_yoast_wpseo_metadesc': ('Cinta transportadora en artesa con estaciones trío de rodillos para arena, áridos, granos, granalla y otros materiales a granel.',
                           'Cinta transportadora para granel con estaciones de tres rodillos (trío) para arena, áridos, granos, granalla y otros materiales.'),
 '_yoast_wpseo_focuskw': ('cinta transportadora en artesa', 'cinta transportadora para granel'),
}
A[27027] = 'Cinta transportadora para granel con rodillos en trío Roca, render 3D'
A[27028] = 'Cinta transportadora para granel con rodillos en trío Roca, render 3D'
A[27029] = 'Cinta transportadora para granel con rodillos en trío Roca, render 3D'
A[27051] = 'Cinta con rodillos en trío Roca en corte: banda en canal sobre estación de tres rodillos'
A[27052] = 'Cinta con rodillos en trío Roca en corte: estación trío y rodillo de retorno'

# ---------- CHEVRON 27019
C[27019] = [
 ('La <strong>cinta transportadora con tacos o chevron</strong> resuelve eso: la banda lleva nervios en V (chevron) o tacos transversales que retienen el material',
  'La <strong>cinta transportadora con banda chevronada o con tacos</strong> resuelve eso: la banda lleva un perfil en V (chevronada) o tacos transversales que retienen el material'),
 ('<h2>Chevron o tacos: cuál conviene</h2>', '<h2>Banda chevronada o con tacos: cuál conviene</h2>'),
 ('<li><strong>Banda chevron</strong> (nervios en V): para granel', '<li><strong>Banda chevronada</strong> (perfil en V): para granel'),
 ('un <a href="https://rocaingenieria.com.ar/producto/elevador-de-cangilones-noria/">elevador de cangilones (noria)</a>',
  'una <a href="https://rocaingenieria.com.ar/producto/elevador-de-cangilones-noria/">noria (elevador a cangilones)</a>'),
 ('<li>Banda chevron o con tacos del ancho adecuado al caudal.</li>', '<li>Banda chevronada o con tacos del ancho adecuado al caudal.</li>'),
 ('<li>Rolo motriz con motorreductor y rolo de cola con tensor.</li>', '<li>Tambor motriz con motorreductor y tambor de cola con tensado por tornillo o por contrapeso.</li>'),
 ('<li><a href="https://rocaingenieria.com.ar/producto/rodillo-de-acero-cinta-transportadora/">rodillos de acero</a> y estaciones',
  '<li><a href="https://rocaingenieria.com.ar/producto/rodillo-de-acero-cinta-transportadora/">Rodillos (rolos) de acero</a> y estaciones'),
 ('<li>Tolva de carga y faldones; laterales', '<li>Tolva de carga y guarderas (faldones); laterales'),
 ('Mirá también la <a href="https://rocaingenieria.com.ar/producto/cinta-transportadora-en-artesa/">cinta en artesa</a>',
  'Mirá también la <a href="https://rocaingenieria.com.ar/producto/cinta-transportadora-en-artesa/">cinta con rodillos en trío</a>'),
 ('Cinta%20transportadora%20con%20tacos%20o%20chevron.', 'Cinta%20transportadora%20con%20banda%20chevronada%20o%20con%20tacos.'),
 ('Con chevron o tacos se sube bastante más', 'Con banda chevronada o con tacos se sube bastante más'),
 ('<h3>¿Se limpia bien la banda chevron?</h3>', '<h3>¿Se limpia bien la banda chevronada?</h3>'),
 ('Sí, con un raspador adecuado al perfil', 'Sí, con un raspador de banda adecuado al perfil'),
]
M[27019] = {
 'post_title': ('Cinta transportadora con tacos o chevron para pendientes', 'Cinta transportadora con banda chevronada o con tacos'),
 'post_excerpt': ('banda de tacos o nervios chevron', 'banda chevronada o con tacos'),
 '_yoast_wpseo_title': ('Cinta transportadora con tacos o chevron (inclinada) | Roca', 'Cinta transportadora con banda chevronada o con tacos | Roca'),
 '_yoast_wpseo_metadesc': ('banda de tacos o nervios chevron', 'banda chevronada o con tacos'),
}
A[27031] = 'Cinta transportadora inclinada con banda chevronada Roca, render 3D'
A[27033] = 'Cinta transportadora inclinada con banda chevronada Roca, render 3D'
A[27053] = 'Banda chevronada con perfil en V de cinta transportadora inclinada Roca'

# ---------- RODILLOS 27020
C[27020] = [
 ('El <strong>transportador de rodillos</strong> (o camino de rodillos) mueve cargas con base firme apoyadas directamente sobre rodillos:',
  'El <strong>transportador de rodillos</strong> (o mesa de rodillos) mueve cargas con base firme apoyadas directamente sobre rodillos (rolos):'),
 ('rodillos de acero a medida para caminos y cintas,', 'rodillos de acero a medida para transportadores de rodillos y cintas,'),
]
M[27020] = {
 'post_excerpt': ('Camino de rodillos por gravedad o motorizado', 'Transportador o mesa de rodillos, por gravedad o motorizado,'),
 '_yoast_wpseo_metadesc': ('Camino de rodillos motorizado o por gravedad', 'Transportador de rodillos motorizado o por gravedad'),
}
A[27054] = 'Transportador de rodillos motorizado Roca con viga, caño y chapa, render 3D'
A[27055] = 'Transportador de rodillos motorizado Roca para perfiles pesados, render 3D'

# ---------- NORIA 27021
C[27021] = [
 ('El <strong>elevador de cangilones</strong>, o <strong>noria</strong>, sube material a granel en vertical: una banda con <strong>cangilones</strong> (baldes) recorre una caja cerrada entre un tambor de pie y uno de cabeza; los cangilones se cargan abajo y descargan arriba.',
  'La <strong>noria</strong>, o <strong>elevador a cangilones</strong> (también llamado elevador de cangilones), sube material a granel en vertical: una <strong>correa</strong> con <strong>cangilones</strong> recorre los tramos cerrados entre el <strong>pie de noria</strong> y el <strong>cabezal</strong>; los cangilones se cargan en el pie y descargan en el cabezal.'),
 ('el elevador de cangilones la sube hasta el separador', 'la noria la sube hasta el separador'),
 ('<li>Caja de pie, ramales y cabeza en chapa de acero, a la altura que necesites.</li>', '<li>Pie de noria, tramos y cabezal en chapa de acero, a la altura que necesites.</li>'),
 ('<li>Tambor de cabeza motriz con motorreductor y tambor de pie con tensor.</li>', '<li>Tambor motriz en el cabezal, con motorreductor, y tambor tensor en el pie.</li>'),
 ('<li>Banda (cinta de noria); otras soluciones', '<li>Correa de noria; otras soluciones'),
 ('inspección y limpieza en el pie.', 'inspección y limpieza en el pie de noria.'),
 ('Elevador%20de%20cangilones%20%28noria%29.', 'Noria%20%28elevador%20a%20cangilones%29.'),
 ('<h3>¿Es de banda o de cadena?</h3><p>Las que fabricamos son de banda con cangilones.', '<h3>¿Es de correa o de cadena?</h3><p>Las que fabricamos son de correa con cangilones.'),
 ('una cinta con tacos o chevron.', 'una cinta con banda chevronada o con tacos.'),
]
M[27021] = {
 'post_title': ('Elevador de cangilones (noria)', NOR),
 'post_excerpt': ('Elevador de cangilones o noria para subir material a granel en vertical, con banda y cangilones,', 'Noria o elevador a cangilones para subir material a granel en vertical, con correa y cangilones,'),
 '_yoast_wpseo_title': ('Elevador de cangilones (noria) a medida | Roca Ingeniería', 'Noria – elevador a cangilones a medida | Roca Ingeniería'),
 '_yoast_wpseo_metadesc': ('Elevador de cangilones o noria para subir', 'Noria o elevador a cangilones para subir'),
 '_yoast_wpseo_focuskw': ('elevador de cangilones', 'noria elevador a cangilones'),
}
A[27058] = 'Noria Roca en corte: cangilones dentro del tramo, render 3D'

# ---------- MONORRIEL 27022
C[27022] = [
 ('El <strong>monorriel aéreo</strong> (o <strong>transportador aéreo de ganchos</strong>) es un transportador colgado:',
  'El <strong>transportador aéreo de ganchos</strong> (o <strong>monorriel</strong>) es un transportador colgado:'),
 ('Monorriel%20a%C3%A9reo%20de%20ganchos.', 'Transportador%20a%C3%A9reo%20de%20ganchos%20%28monorriel%29.'),
]
M[27022] = {
 'post_title': ('Monorriel aéreo transportador de ganchos', 'Transportador aéreo de ganchos (monorriel)'),
 'post_excerpt': ('Monorriel aéreo con ganchos para colgar piezas', 'Transportador aéreo de ganchos (monorriel) para colgar piezas'),
 '_yoast_wpseo_title': ('Monorriel aéreo transportador de ganchos a medida | Roca', 'Transportador aéreo de ganchos (monorriel) a medida | Roca'),
 '_yoast_wpseo_metadesc': ('Monorriel aéreo con ganchos para colgar y mover piezas', 'Transportador aéreo de ganchos (monorriel) para colgar y mover piezas'),
 '_yoast_wpseo_focuskw': ('monorriel aéreo', 'transportador aéreo de ganchos'),
}
for i in (27047, 27048, 27049):
    A[i] = 'Transportador aéreo de ganchos (monorriel) Roca, render 3D'

# ---------- SINFÍN 26871
C[26871] = [
 ('El <strong>sinfín transportador</strong> (o tornillo transportador) es un equipo que mueve material a granel entre etapas de un proceso mediante una espira helicoidal que gira dentro de una canaleta o un tubo.',
  'La <strong>rosca transportadora o sinfín</strong> es un equipo que mueve material a granel entre etapas de un proceso mediante una espira helicoidal que gira dentro de una batea (canal en U) o un tubo.'),
 ('fabricamos cada sinfín transportador a medida, en el país.', 'fabricamos cada rosca transportadora a medida, en el país.'),
 ('<h2>Sinfín transportador de fabricación propia, sin depender de importación</h2>', '<h2>Rosca transportadora de fabricación propia, sin depender de importación</h2>'),
 ('Roca Ingeniería fabrica sinfines transportadores a medida para', 'Roca Ingeniería fabrica roscas transportadoras (sinfines) a medida para'),
 ('<h2>Usos del sinfín transportador</h2>', '<h2>Usos de la rosca transportadora</h2>'),
 ('<li>Transporte horizontal o inclinado de granos, harinas, cemento, arena y escorias.</li>',
  '<li>Transporte horizontal o inclinado de granos, harinas, cemento, arena y escorias (en el agro también se lo conoce como chimango).</li>'),
 ('el material retrocede en la canaleta;', 'el material retrocede en la batea;'),
 ('Sinf%C3%ADn%20transportador%20a%20medida.', 'Rosca%20transportadora%20%28sinf%C3%ADn%29%20a%20medida.'),
 ('<h3>¿Qué material conviene para un sinfín transportador?</h3>', '<h3>¿Qué material conviene para una rosca transportadora?</h3>'),
]
M[26871] = {
 'post_title': ('Sinfín Transportador a Medida', 'Rosca transportadora (sinfín)'),
 'post_excerpt': ('Sinfín transportador de fabricación propia,', 'Rosca transportadora (sinfín) de fabricación propia,'),
 '_yoast_wpseo_title': ('Sinfín Transportador a Medida | Roca Ingeniería', 'Rosca transportadora (sinfín) a medida | Roca Ingeniería'),
 '_yoast_wpseo_metadesc': ('Sinfín transportador a medida,', 'Rosca transportadora o sinfín a medida,'),
 '_yoast_wpseo_focuskw': ('sinfín transportador', 'rosca transportadora'),
}
for i in (27039, 27040, 27041):
    A[i] = 'Rosca transportadora (sinfín) Roca en corte: espira helicoidal dentro de la batea, render 3D'

# ---------- BALANZA 27062
C[27062] = [
 ('(también llamada balanza de caudal másico o <strong>pesaje continuo</strong>)', '(también llamada <strong>balanza dinámica</strong>, de caudal másico o de <strong>pesaje continuo</strong>)'),
 ('alejada del punto de carga, de las curvas y de la cabeza,', 'alejada del punto de carga, de las curvas y del tambor motriz,'),
 ('mirá la <a href="https://rocaingenieria.com.ar/producto/cinta-transportadora-en-artesa/">cinta en artesa</a>',
  'mirá la <a href="https://rocaingenieria.com.ar/producto/cinta-transportadora-en-artesa/">cinta para granel con rodillos en trío</a>'),
]

# ---------- REPUESTOS SINFÍN
C[26970] = [
 ('es un tornillo transportador armado:', 'es una rosca transportadora armada:'),
 ('dentro de una canaleta o un tubo', 'dentro de una batea o un tubo'),
 ('Un transportador a tornillo tiene dos partes', 'Una rosca transportadora tiene dos partes'),
 ('golpes contra la canaleta', 'golpes contra la batea'),
 ('entre la espira y la canaleta por desgaste', 'entre la espira y la batea por desgaste'),
]
M[26970] = {'post_excerpt': ('Tornillo sinfín armado,', 'Rosca transportadora (sinfín) armada,')}
C[26936] = [
 ('la hélice de un tornillo transportador fabricada', 'la hélice de una rosca transportadora, fabricada'),
 ('contra el material y la canaleta.', 'contra el material y la batea.'),
 ('entre la espira y la canaleta;', 'entre la espira y la batea;'),
]
C[26934] = [
 ('al girar dentro de una canaleta o un tubo', 'al girar dentro de una batea o un tubo'),
 ('daños en la canaleta.', 'daños en la batea.'),
 ('aumentó la luz con la canaleta y', 'aumentó la luz con la batea y'),
 ('aumenta la luz con la canaleta,', 'aumenta la luz con la batea,'),
]
M[26934] = {'post_excerpt': [('sinfines y tornillos transportadores', 'sinfines y roscas transportadoras'), ('daños en la canaleta', 'daños en la batea')]}

# ---------- CANGILONES: en noria el elemento es la correa
def cang(extra=()):
    base = [
     ('Según tu banda y el cangilón original', 'Según tu correa y el cangilón original'),
     ('paso entre cangilones en la banda, o mandanos', 'paso entre cangilones en la correa, o mandanos'),
    ]
    return base + list(extra)
C[26932] = cang([
 ('es un balde de polietileno, nylon o uretano que se abulona a la banda de un elevador de cangilones (noria)',
  'es una pieza de polietileno, nylon o uretano que se abulona a la correa de una noria (elevador a cangilones)'),
 ('por metro lineal de banda', 'por metro lineal de correa'),
 ('menos perforaciones en la banda.', 'menos perforaciones en la correa.'),
 ('protege la banda y el resto de la noria', 'protege la correa y el resto de la noria'),
 ('paso entre cangilones en la banda y ancho de banda;', 'paso entre cangilones en la correa y ancho de correa;'),
])
M[26932] = {'post_excerpt': ('por metro lineal de banda', 'por metro lineal de correa')}
C[26930] = cang([
 ('muy cerca uno del otro en la banda', 'muy cerca uno del otro en la correa'),
 ('piezas por metro de banda.', 'piezas por metro de correa.'),
 ('ancho de banda y paso entre cangilones;', 'ancho de correa y paso entre cangilones;'),
 ('se montan en la banda?</h3>', 'se montan en la correa?</h3>'),
])
M[26930] = {'post_excerpt': ('en la banda', 'en la correa'), '_yoast_wpseo_metadesc': ('montaje cercano en la banda', 'montaje cercano en la correa')}
C[26928] = cang([
 ('evita daños en la banda y paradas', 'evita daños en la correa y paradas'),
 ('ancho de banda y paso entre cangilones;', 'ancho de correa y paso entre cangilones;'),
])
C[26926] = cang([
 ('se abulona a la banda de una noria', 'se abulona a la correa de una noria'),
 ('faltantes en la banda;', 'faltantes en la correa;'),
 ('cuida la banda y el resto del elevador', 'cuida la correa y el resto del elevador'),
 ('ancho de banda y paso entre cangilones;', 'ancho de correa y paso entre cangilones;'),
])
