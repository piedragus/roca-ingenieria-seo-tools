<?php
$R=json_decode(file_get_contents('/tmp/relacionados-20261207.json'),true);
$dir='/www/rocaingenieria.com.ar/backups-roca/20261207/';
foreach($R as $id=>$v){
 $c=get_post_field('post_content',$id); file_put_contents($dir."$id-pre-relacionados.html",$c);
 $c=str_replace('filtro-multibolsa/.','filtro-multibolsa/',$c);
 if(stripos($c,'Productos relacionados')===false){
  $lis=[]; preg_match_all('~<li>.*?</li>~',$v['block'],$m);
  foreach($m[0] as $li){ preg_match('~href="([^"]+)"~',$li,$h); if(strpos($c,$h[1])===false) $lis[]=$li; }
  if($lis) $c=rtrim($c)."\n\n<h2>Productos relacionados</h2>\n<ul>\n".implode("\n",$lis)."\n</ul>";
  echo "$id +",count($lis),"\n";
 }
 wp_update_post(['ID'=>(int)$id,'post_content'=>$c]);
}
rocket_clean_domain();
