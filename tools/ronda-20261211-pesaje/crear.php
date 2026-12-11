<?php
$n=json_decode(file_get_contents('/www/rocaingenieria.com.ar/backups-roca/pesaje-20261211/nueva.json'),true);
foreach($n as $k=>$c){
  if($e=get_page_by_path($c['slug'],OBJECT,'product')){ echo "$k ya existe {$e->ID}\n"; continue; }
  $p=new WC_Product_Simple(); $p->set_name($c['title']); $p->set_slug($c['slug']); $p->set_status('draft');
  $p->set_description($c['content']); $p->set_short_description($c['excerpt']); $p->set_category_ids([73]);
  $p->set_catalog_visibility('visible'); $id=$p->save();
  update_post_meta($id,'_yoast_wpseo_title',$c['ytitle']); update_post_meta($id,'_yoast_wpseo_metadesc',$c['ymeta']); update_post_meta($id,'_yoast_wpseo_focuskw',$c['kw']);
  echo "$k creado $id ",get_preview_post_link($id),"\n";
}
