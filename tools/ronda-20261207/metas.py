import json
U={ # id: (ytitle or None, ymeta or None, kw or None)
26873:(None,'Granalla de acero esférica y angular en stock en Buenos Aires. USD 1,35/kg + IVA, entrega en AMBA o con tu transporte. Tipos y granulometrías.',None),
26615:('O-ring de tolva de granallado | Roca Ingeniería','O-ring para el cierre de tolvas de granallado y arenado: mantiene el sellado hermético de la tolva para que trabaje a presión sin fugas. Consultá.','o-ring de tolva de granallado'),
26542:('Carcasa filtrante de cartuchos para líquidos | Roca','Carcasas filtrantes de cartuchos para quitar impurezas y partículas sólidas de líquidos, desde agua potable hasta productos químicos corrosivos.','carcasa filtrante de cartuchos'),
26546:(None,'Cintas transportadoras industriales a medida: planas, inclinadas, fijas o móviles, con pesaje continuo. Repuestos y servicio propio. Cotizá.',None),
26773:(None,'Granalladora de cinta de goma o de eslabones (tumblast) línea CG, de 1 o 2 turbinas, para piezas a granel. Repuestos propios. Cotizá por WhatsApp.',None),
25752:(None,'Granalladora de gancho o ganchera serie GAN con turbinas propias, sin aire comprimido, para piezas pesadas o que no pueden golpearse. Cotizá.',None),
2573:('Granalladora de tambor rotativo para fundición | Roca',None,'granalladora de tambor'),
2570:('Tolva de granallado y arenado portátil | Roca Ingeniería',None,'tolva de granallado'),
2569:('Cabina de granallado por succión | Fabricante | Roca',None,'cabina de granallado'),
1620:('Repuestos para granalladoras y turbinas | Roca Ingeniería',None,'repuestos para granalladoras'),
25750:('Mangas filtrantes para filtros de mangas | Roca',None,'mangas filtrantes'),
26563:('Filtro multibolsa G4, M5, F8 y HEPA | Roca Ingeniería',None,None),
26702:('Cartuchos filtrantes para polvo y humo | Roca Ingeniería','Cartuchos filtrantes para polvo, humo y aire, 100% sintéticos y lavables. Estándar o a medida, con telas especiales y servicio de recambio de cartuchos.',None),
26567:('Ciclones separadores para aspiración industrial | Roca','Ciclones separadores que decantan el particulado pesado antes del filtro, con poco mantenimiento. Protegen y alargan la vida de los filtros. Diseños a medida.',None),
2576:('Aspiradores de cartuchos inclinados línea CA | Roca','Aspiradores de cartuchos línea CA de 10 a 432 m³/min. Cartuchos estándar de fácil reposición, limpieza por pulse jet y diseño modular. Consultá.',None),
26723:('Aspiradores de cartuchos verticales línea CL | Roca','Aspiradores de cartuchos verticales línea CL de tapa cuadrada: menor inversión, mejor descarga de polvo y mantenimiento simple por puerta frontal.',None),
26552:('Cuartos de granallado y arenado industrial | Roca','Cuartos de granallado y arenado modulares a medida: recuperación de abrasivo, revestimiento interno de goma y aspiración de polvo propia. Cotizá tu cuarto.','cuarto de granallado'),
25756:('Turbina de granallado T4 monoblock | Fabricante | Roca','Turbina de granallado T4 de fabricación propia: rueda monoblock de Ø380 mm, potencias de 10 a 30 HP y piezas de fundición antidesgaste. Repuestos en stock.',None),
1610:('Nosotros: fabricantes de granalladoras en Argentina | Roca',None,'fabricantes de granalladoras'),
26045:('Política de calidad | Roca Ingeniería',None,None),
26647:(None,'Protector de tapa curvo para turbinas de granallado, en material antiabrasivo, en distintas medidas. Protege la turbina y alarga su vida útil. Consultá.','protector de tapa de turbina'),
26642:(None,'Rueda de turbina de granallado: la pieza que impulsa la granalla. Fabricada en fundición antiabrasiva para durar más. Repuesto propio, consultá por WhatsApp.','rueda de turbina de granallado'),
26895:(None,None,'goma antiabrasiva en rollo'),
26591:(None,'Gatillo neumático dead man para manguera de granallado: corta el chorro si el operario suelta la mano. Sirve en cualquier manguera, cabina o tolva.',None),
26601:(None,'Válvula dosificadora para regular el caudal de abrasivo en la manguera de granallado de tolvas y cabinas, para optimizar el consumo y el rendimiento.','válvula dosificadora de abrasivo'),
26599:(None,'Acople de boquilla para granallado y arenado: une la boquilla con la manguera de forma segura y duradera. Para tolvas y cabinas de granallado.','acople de boquilla para granallado'),
26789:(None,'Abrasivo mineral garnet de alta pureza para granallado y arenado en obra: poco polvo y rugosidad controlada. Consultá precio y entrega por WhatsApp.',None),
26471:('Filtros de mangas industriales | Roca Ingeniería',None,None),
25794:('Pedir presupuesto de granalladoras y granalla | Roca','Pedí presupuesto de granalladoras, granalla de acero, aspiradores de polvo y repuestos. Contanos tu pieza y tu producción y te respondemos a la brevedad.',None),
}
for i,(t,m,k) in U.items():
    if t: assert len(t)<=60,(i,len(t))
    if m: assert 115<=len(m)<=158,(i,len(m),m)
json.dump(U,open('metas.json','w'),ensure_ascii=False); print(len(U))
