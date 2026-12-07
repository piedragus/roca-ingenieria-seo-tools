<?php
$n=json_decode(file_get_contents('/tmp/nuevas-20261207.json'),true);
foreach(['mesa'=>26989] as $k=>$id){ $c=$n[$k];
  wp_update_post(['ID'=>$id,'post_content'=>$c['content'],'post_excerpt'=>$c['excerpt']]);
  update_post_meta($id,'_yoast_wpseo_metadesc',$c['ymeta']); echo "$k $id ",get_post_status($id),"\n"; }
