<?php
$q=new WP_Query(['post_type'=>['page','post','product'],'post_status'=>'publish','posts_per_page'=>-1,'fields'=>'ids']);
$out=[];
foreach($q->posts as $id){
 $c=get_post_field('post_content',$id); $txt=wp_strip_all_tags(strip_shortcodes(preg_replace('/\[\/?et_pb[^\]]*\]/',' ',$c)));
 preg_match_all('/<h1/i',$c,$h1); preg_match_all('/<h2/i',$c,$h2);
 preg_match_all('/<img[^>]*>/i',$c,$imgs); $noalt=0; foreach($imgs[0] as $im) if(!preg_match('/alt="[^"]+"/',$im)) $noalt++;
 preg_match_all('#href="https?://(www\.)?rocaingenieria\.com\.ar[^"]*"#',$c,$il);
 $out[]=['id'=>$id,'type'=>get_post_type($id),'url'=>get_permalink($id),'title'=>get_the_title($id),
 'ytitle'=>get_post_meta($id,'_yoast_wpseo_title',true),'ymeta'=>get_post_meta($id,'_yoast_wpseo_metadesc',true),
 'kw'=>get_post_meta($id,'_yoast_wpseo_focuskw',true),'noindex'=>get_post_meta($id,'_yoast_wpseo_meta-robots-noindex',true),
 'words'=>str_word_count(remove_accents($txt)),'h1'=>count($h1[0]),'h2'=>count($h2[0]),'imgs'=>count($imgs[0]),'noalt'=>$noalt,
 'intlinks'=>count($il[0]),'thumb'=>get_post_thumbnail_id($id)?1:0,'faq'=>stripos($c,'Preguntas frecuentes')!==false?1:0,
 'wa'=>stripos($c,'wa.me')!==false?1:0,'excerpt'=>strlen(get_post_field('post_excerpt',$id)),'modified'=>get_post_field('post_modified',$id)];
}
file_put_contents('/tmp/auditoria-20261207.json',json_encode($out,JSON_UNESCAPED_UNICODE)); echo count($out),"\n";
