<?php
$cambios=json_decode(file_get_contents('/tmp/cambios-20261207.json'),true);
$dir='/www/rocaingenieria.com.ar/backups-roca/20261207'; @mkdir($dir,0755,true);
function bk($id,$dir){ $p=get_post($id); file_put_contents("$dir/$id.html",$p->post_content);
  file_put_contents("$dir/$id.meta.json",json_encode(['status'=>$p->post_status,'ytitle'=>get_post_meta($id,'_yoast_wpseo_title',true),'ymeta'=>get_post_meta($id,'_yoast_wpseo_metadesc',true),'kw'=>get_post_meta($id,'_yoast_wpseo_focuskw',true)],JSON_UNESCAPED_UNICODE)); }
foreach($cambios as $slug=>$c){
  $p=get_page_by_path($slug,OBJECT,'product'); if(!$p){echo "$slug NO EXISTE\n";continue;}
  if(!file_exists("$dir/{$p->ID}.html")) bk($p->ID,$dir);
  $r=wp_update_post(['ID'=>$p->ID,'post_content'=>$c['content']],true);
  if(!empty($c['ytitle'])) update_post_meta($p->ID,'_yoast_wpseo_title',$c['ytitle']);
  if(!empty($c['ymeta'])) update_post_meta($p->ID,'_yoast_wpseo_metadesc',$c['ymeta']);
  if(!empty($c['kw'])) update_post_meta($p->ID,'_yoast_wpseo_focuskw',$c['kw']);
  echo $slug,' ',$p->ID,' ',is_wp_error($r)?$r->get_error_message():'OK',"\n";
}
// guía de granalla (página)
$pg=get_page_by_path('granalla-de-acero'); bk($pg->ID,$dir);
$c=str_replace(' Consultá descuentos por volumen.','',$pg->post_content);
$n=substr_count($pg->post_content,'descuentos por volumen');
wp_update_post(['ID'=>$pg->ID,'post_content'=>$c]);
update_post_meta($pg->ID,'_yoast_wpseo_title','Granalla de acero USD 1,35/kg + IVA: esférica y angular en stock');
update_post_meta($pg->ID,'_yoast_wpseo_metadesc','Granalla de acero esférica y angular en stock en Buenos Aires. USD 1,35/kg + IVA (USD 1,63 con IVA), entrega en AMBA o con tu transporte. Guía de tipos y granulometrías.');
echo "guia {$pg->ID} OK (menciones descuentos antes: $n, despues: ",substr_count($c,'descuentos por volumen'),")\n";
if(function_exists('rocket_clean_domain')) rocket_clean_domain();
