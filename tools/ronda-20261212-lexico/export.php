<?php
$ids=[26546,27017,27018,27019,27020,27021,27022,26871,27062,26970,26936,26934,26932,26930,26928,26926];
$out=[];
foreach($ids as $id){$p=get_post($id); if(!$p){$out[$id]=null;continue;}
 $imgs=[];
 $thumb=get_post_thumbnail_id($id); if($thumb)$imgs[]=$thumb;
 $g=get_post_meta($id,'_product_image_gallery',true); if($g)$imgs=array_merge($imgs,array_map('intval',explode(',',$g)));
 $alts=[]; foreach(array_unique($imgs) as $a){$alts[$a]=['alt'=>get_post_meta($a,'_wp_attachment_image_alt',true),'title'=>get_the_title($a),'caption'=>wp_get_attachment_caption($a)];}
 $out[$id]=['post_type'=>$p->post_type,'post_status'=>$p->post_status,'post_name'=>$p->post_name,'permalink'=>get_permalink($id),'post_title'=>$p->post_title,'post_content'=>$p->post_content,'post_excerpt'=>$p->post_excerpt,
 '_yoast_wpseo_title'=>get_post_meta($id,'_yoast_wpseo_title',true),'_yoast_wpseo_metadesc'=>get_post_meta($id,'_yoast_wpseo_metadesc',true),'_yoast_wpseo_focuskw'=>get_post_meta($id,'_yoast_wpseo_focuskw',true),
 '_yoast_wpseo_opengraph-title'=>get_post_meta($id,'_yoast_wpseo_opengraph-title',true),'_yoast_wpseo_opengraph-description'=>get_post_meta($id,'_yoast_wpseo_opengraph-description',true),'_yoast_wpseo_twitter-title'=>get_post_meta($id,'_yoast_wpseo_twitter-title',true),'_yoast_wpseo_twitter-description'=>get_post_meta($id,'_yoast_wpseo_twitter-description',true),
 'images'=>$alts];}
$d='/www/rocaingenieria.com.ar/backups-roca/lexico-20261212'; @mkdir($d,0755,true);
file_put_contents("$d/backup.json",json_encode($out,JSON_PRETTY_PRINT|JSON_UNESCAPED_UNICODE|JSON_UNESCAPED_SLASHES));
echo "ok ".count($out)."\n";
