import json
C={'aspiradores-industriales':('Aspiradores industriales y colectores de polvo | Roca','Aspiradores industriales y colectores de polvo de cartuchos y de mangas, ciclones y decantadores, de fabricación propia. Asesoramiento técnico por WhatsApp.'),
'cartucho':('Aspiradores de cartuchos industriales | Roca Ingeniería','Aspiradores de cartuchos industriales para polvo y humo, líneas CA y CL de fabricación propia, con limpieza pulse jet. Soluciones a medida. Consultá.'),
'turbina':('Granalladoras por turbina centrífuga | Roca Ingeniería','Granalladoras por turbina centrífuga de fabricación propia: cinta, gancho, mesa rotativa y estructuras, con recirculación de abrasivo y control de polvo.'),
'aire-comprimido':('Granalladoras por aire comprimido | Roca Ingeniería','Granalladoras por aire comprimido: tolvas portátiles, cabinas y cuartos de granallado manual, para piezas grandes, producción variada y trabajos en obra.'),
'abrasivos-industriales-granallado-arenado':('Abrasivos para granallado y arenado | Roca Ingeniería','Abrasivos para granallado y arenado: granalla de acero esférica y angular en stock, granalla inoxidable, garnet, óxido de aluminio y microesferas.')}
for k,(t,m) in C.items(): assert len(t)<=60 and 115<=len(m)<=158,(k,len(t),len(m))
json.dump(C,open('cats.json','w'),ensure_ascii=False)
