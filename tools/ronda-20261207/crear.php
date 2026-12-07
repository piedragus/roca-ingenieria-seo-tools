<?php
$n=json_decode(file_get_contents('/tmp/nuevas-20261207.json'),true);
$ref=get_page_by_path('granalladora-gancho',OBJECT,'product');
$cats=wp_get_post_terms($ref->ID,'product_cat',['fields'=>'ids']);
foreach($n as $k=>$c){
  if($e=get_page_by_path($c['slug'],OBJECT,'product')){ echo "$k ya existe {$e->ID}\n"; continue; }
  $p=new WC_Product_Simple(); $p->set_name($c['title']); $p->set_slug($c['slug']); $p->set_status('draft');
  $p->set_description($c['content']); $p->set_short_description($c['excerpt']); $p->set_category_ids($cats);
  $p->set_catalog_visibility('visible'); $id=$p->save();
  update_post_meta($id,'_yoast_wpseo_title',$c['ytitle']); update_post_meta($id,'_yoast_wpseo_metadesc',$c['ymeta']); update_post_meta($id,'_yoast_wpseo_focuskw',$c['kw']);
  echo "$k creado $id (borrador) ",get_preview_post_link($id),"\n";
}
