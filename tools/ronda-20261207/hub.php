<?php
global $wpdb; $h=json_decode(file_get_contents('/tmp/hub-20261207.json'),true);
$tt=$wpdb->get_var("select term_taxonomy_id from {$wpdb->term_taxonomy} where term_id=66 and taxonomy='product_cat'");
$wpdb->update($wpdb->term_taxonomy,['description'=>$h['html']],['term_taxonomy_id'=>$tt]); clean_term_cache(66,'product_cat');
$m=get_option('wpseo_taxonomy_meta'); $m['product_cat'][66]['wpseo_title']=$h['ytitle']; $m['product_cat'][66]['wpseo_desc']=$h['ymeta']; $m['product_cat'][66]['wpseo_focuskw']='granalladoras industriales';
update_option('wpseo_taxonomy_meta',$m);
if(class_exists('Yoast\WP\SEO\Repositories\Indexable_Repository')){ try{ $r=YoastSEO()->classes->get(Yoast\WP\SEO\Repositories\Indexable_Repository::class); $i=$r->find_by_id_and_type(66,'term'); if($i){$i->title=$h['ytitle'];$i->description=$h['ymeta'];$i->save();} }catch(Throwable $e){echo $e->getMessage();} }
rocket_clean_domain(); echo "ok ",strlen(term_description(66)),"\n";
