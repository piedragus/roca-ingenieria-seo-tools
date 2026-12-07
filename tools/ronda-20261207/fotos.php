<?php
$id=26989; set_post_thumbnail($id,26991); update_post_meta($id,'_product_image_gallery','26993,26992');
foreach([26991=>'Granalladora de mesa rotativa Roca línea DIS',26992=>'Granalladora de mesa rotativa Roca con elevador de cangilones y tablero eléctrico',26993=>'Plato giratorio de granalladora de mesa rotativa con matrices de extrusión'] as $m=>$alt){
 update_post_meta($m,'_wp_attachment_image_alt',$alt); wp_update_post(['ID'=>$m,'post_title'=>$alt]); }
echo "ok ",get_post_thumbnail_id($id),"\n";
