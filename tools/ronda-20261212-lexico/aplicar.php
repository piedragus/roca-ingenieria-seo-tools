<?php
$d = json_decode(file_get_contents(__DIR__.'/nuevo.json'), true);
foreach ($d as $id => $v) {
  $id = (int)$id; $slug0 = get_post_field('post_name', $id);
  $up = ['ID' => $id, 'post_content' => $v['post_content']];
  foreach (['post_title','post_excerpt'] as $f) if (isset($v[$f])) $up[$f] = $v[$f];
  $r = wp_update_post(wp_slash($up), true);
  if (is_wp_error($r)) { echo "ERR $id ".$r->get_error_message()."\n"; continue; }
  foreach (['_yoast_wpseo_title','_yoast_wpseo_metadesc','_yoast_wpseo_focuskw'] as $f) if (isset($v[$f])) update_post_meta($id, $f, wp_slash($v[$f]));
  foreach ($v['alts'] as $aid => $alt) update_post_meta((int)$aid, '_wp_attachment_image_alt', wp_slash($alt));
  clean_post_cache($id);
  $slug1 = get_post_field('post_name', $id);
  $ok = (get_post_field('post_content',$id) === $v['post_content']) ? 'ok' : 'DIFF';
  echo "$id $ok slug ".($slug0===$slug1?'igual':"CAMBIO $slug0 -> $slug1")."\n";
  if (function_exists('rocket_clean_post')) rocket_clean_post($id);
}
