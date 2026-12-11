<?php
// actualiza textos de los borradores (sin publicar)
$n=json_decode(file_get_contents('/tmp/nuevas-20261210-cintas.json'),true);
$ids=['plana'=>27017,'artesa'=>27018,'chevron'=>27019,'rodillos'=>27020,'noria'=>27021,'monorriel'=>27022];
foreach($ids as $k=>$id){ $c=$n[$k];
  $p=wc_get_product($id); $p->set_description($c['content']); $p->set_short_description($c['excerpt']); $p->save();
  update_post_meta($id,'_yoast_wpseo_title',$c['ytitle']); update_post_meta($id,'_yoast_wpseo_metadesc',$c['ymeta']); update_post_meta($id,'_yoast_wpseo_focuskw',$c['kw']);
  echo "$k $id actualizado (".get_post_status($id).")\n"; }
// sinfin 26871: numero de WhatsApp con 9
$p=wc_get_product(26871); $d=$p->get_description(); $d2=str_replace('wa.me/541139016625','wa.me/5491139016625',$d);
if($d2!==$d){ $p->set_description($d2); $p->save(); echo "26871 wa corregido\n"; }
