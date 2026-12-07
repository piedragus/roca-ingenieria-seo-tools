<?php
$C=json_decode(file_get_contents('/tmp/cats-20261207.json'),true); $o=get_option('wpseo_taxonomy_meta');
file_put_contents('/www/rocaingenieria.com.ar/backups-roca/20261207/wpseo_taxonomy_meta.pre.json',json_encode($o));
foreach($C as $slug=>$v){ $t=get_term_by('slug',$slug,'product_cat'); if(!$t){echo "no $slug\n";continue;}
 $o['product_cat'][$t->term_id]['wpseo_title']=$v[0]; $o['product_cat'][$t->term_id]['wpseo_desc']=$v[1];
 try{ $i=YoastSEO()->classes->get(Yoast\WP\SEO\Repositories\Indexable_Repository::class)->find_by_id_and_type($t->term_id,'term'); if($i){$i->title=$v[0];$i->description=$v[1];$i->save();} }catch(Throwable $e){}
 echo "$slug ok\n"; }
update_option('wpseo_taxonomy_meta',$o); rocket_clean_domain();
