<?php
require '/www/rocaingenieria.com.ar/htdocs/wp-load.php';
$bk = '/www/rocaingenieria.com.ar/backups-roca/20261208';
@mkdir($bk, 0750, true);
// 1. Presupuesto
$p = get_post(25794);
file_put_contents("$bk/25794-pre-ronda.json", json_encode($p));
$wa = 'https://wa.me/541139016625?text=' . rawurlencode('Hola, Roca Ingeniería. Quiero pedir un presupuesto.');
$html = '[et_pb_section admin_label="section"][et_pb_row admin_label="row"][et_pb_column type="4_4"][et_pb_text admin_label="Text"]'
 . '<h2>Pedí tu presupuesto</h2>'
 . '<p>La forma más rápida es por WhatsApp: te respondemos en el día hábil.</p>'
 . '<p><a href="'.$wa.'" target="_blank" rel="noopener" style="display:inline-block;background:#25D366;color:#fff;padding:14px 24px;border-radius:6px;font-weight:700;text-decoration:none">Pedir presupuesto por WhatsApp</a></p>'
 . '<p>También podés escribirnos a <a href="mailto:contacto@rocaingenieria.com.ar">contacto@rocaingenieria.com.ar</a> o usar el <a href="/#contacto">formulario de contacto</a>.</p>'
 . '<h3>Para cotizar más rápido, contanos</h3><ul>'
 . '<li>Qué necesitás: equipo, repuesto o granalla (tipo y cantidad).</li>'
 . '<li>Para equipos: qué piezas vas a granallar o filtrar, tamaños y producción esperada.</li>'
 . '<li>Para repuestos: modelo del equipo y, si podés, una foto de la pieza.</li>'
 . '<li>Lugar de entrega (entregamos en AMBA o retirás con tu transporte).</li></ul>'
 . '[/et_pb_text][/et_pb_column][/et_pb_row][/et_pb_section]';
kses_remove_filters();
wp_update_post(['ID'=>25794,'post_content'=>$html]);
echo "presupuesto ok\n";
// 2. WP Rocket
$r = get_option('wp_rocket_settings');
file_put_contents("$bk/wp_rocket_settings.pre-ronda.json", json_encode($r));
$r['purge_cron_interval'] = 7; $r['purge_cron_unit'] = 'DAY_IN_SECONDS';
$ex = $r['delay_js_exclusions'] ?? []; if (!in_array('joinchat', $ex)) $ex[] = 'joinchat'; $r['delay_js_exclusions'] = $ex;
update_option('wp_rocket_settings', $r);
echo "rocket ok\n";
if (function_exists('rocket_clean_domain')) rocket_clean_domain();
echo "cache limpia\n";
