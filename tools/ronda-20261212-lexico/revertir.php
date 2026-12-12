<?php
// Revierte la ronda de léxico 2026-12-12: restaura título, contenido, extracto, Yoast y alts desde backup.json
$d = json_decode(file_get_contents(__DIR__.'/backup.json'), true);
foreach ($d as $id => $v) { if (!$v) continue; $id=(int)$id;
  wp_update_post(wp_slash(['ID'=>$id,'post_title'=>$v['post_title'],'post_content'=>$v['post_content'],'post_excerpt'=>$v['post_excerpt']]));
  foreach (['_yoast_wpseo_title','_yoast_wpseo_metadesc','_yoast_wpseo_focuskw'] as $f) update_post_meta($id,$f,wp_slash($v[$f]));
  foreach ($v['images'] as $aid=>$i) update_post_meta((int)$aid,'_wp_attachment_image_alt',wp_slash($i['alt']));
  if (function_exists('rocket_clean_post')) rocket_clean_post($id);
  echo "revertido $id\n"; }
