<?php
$U=json_decode(file_get_contents('/tmp/metas-20261207.json'),true); $bk=[];
foreach($U as $id=>$v){ [$t,$m,$k]=$v;
 $bk[$id]=['t'=>get_post_meta($id,'_yoast_wpseo_title',true),'m'=>get_post_meta($id,'_yoast_wpseo_metadesc',true),'k'=>get_post_meta($id,'_yoast_wpseo_focuskw',true)];
 if($t) update_post_meta($id,'_yoast_wpseo_title',$t); if($m) update_post_meta($id,'_yoast_wpseo_metadesc',$m); if($k) update_post_meta($id,'_yoast_wpseo_focuskw',$k);
 try{ $r=YoastSEO()->classes->get(Yoast\WP\SEO\Repositories\Indexable_Repository::class); $i=$r->find_by_id_and_type((int)$id,'post'); if($i){ if($t)$i->title=$t; if($m)$i->description=$m; $i->save(); } }catch(Throwable $e){ echo "yoast $id ",$e->getMessage(),"\n"; }
}
file_put_contents('/www/rocaingenieria.com.ar/backups-roca/20261207/metas-pre.json',json_encode($bk,JSON_UNESCAPED_UNICODE));
rocket_clean_domain(); echo "ok ",count($U),"\n";
