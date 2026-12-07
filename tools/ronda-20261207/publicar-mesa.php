<?php
$M='https://rocaingenieria.com.ar/producto/granalladora-mesa-rotativa-plato-giratorio/';
$n=json_decode(file_get_contents('/tmp/nuevas-20261207.json'),true);
$dir='/www/rocaingenieria.com.ar/backups-roca/20261207/'; @mkdir($dir,0755,true);
foreach([25752,26773] as $i) file_put_contents("$dir/$i-pre-mesa.html",get_post_field('post_content',$i));
wp_update_post(['ID'=>26989,'post_content'=>$n['mesa']['content'],'post_status'=>'publish']);
$g=get_post_field('post_content',25752);
$old='<li><strong><a href="https://rocaingenieria.com.ar/producto/granalladora-de-cinta-rotativa-industrial-tumblast-linea-cg/">';
if(strpos($g,$M)===false && strpos($g,$old)!==false){
 $g=str_replace($old,'<li><strong><a href="'.$M.'">Granalladora de mesa rotativa</a>:</strong> piezas planas o delicadas que se apoyan sobre un plato giratorio, como moldes, matrices y bridas.</li>'."\n".$old,$g);
 $g=str_replace('<h2>¿Gancho, cinta rotativa o estructuras?</h2>','<h2>¿Gancho, mesa rotativa, cinta o estructuras?</h2>',$g);
 wp_update_post(['ID'=>25752,'post_content'=>$g]); echo "gancho ok\n"; }
$t=get_post_field('post_content',26773);
$o2='sin contacto entre sí.</p>';
if(strpos($t,$M)===false && strpos($t,$o2)!==false){
 $t=str_replace($o2,'sin contacto entre sí. Si son planas o delicadas y se pueden apoyar, conviene la <a href="'.$M.'">granalladora de mesa rotativa</a>.</p>',$t);
 wp_update_post(['ID'=>26773,'post_content'=>$t]); echo "tumblast ok\n"; }
rocket_clean_domain(); echo get_post_status(26989)," ",get_permalink(26989),"\n";
