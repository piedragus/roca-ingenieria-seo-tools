<?php
/* Aplica ronda2.json (subido a /tmp/ronda2-20261207.json). Backup de cada post en backups-roca/20261207/ID-pre-ronda2.json */
$d   = json_decode( file_get_contents( '/tmp/ronda2-20261207.json' ), true );
$bk  = '/www/rocaingenieria.com.ar/backups-roca/20261207/';
$rep = YoastSEO()->classes->get( Yoast\WP\SEO\Repositories\Indexable_Repository::class );
foreach ( $d as $id => $v ) {
	if ( ! is_numeric( $id ) ) { continue; }
	$id = (int) $id;
	$p  = get_post( $id );
	if ( ! $p ) { echo "NO $id\n"; continue; }
	$f = $bk . $id . '-pre-ronda2.json';
	if ( ! file_exists( $f ) ) {
		file_put_contents( $f, wp_json_encode( array( 'title' => $p->post_title, 'excerpt' => $p->post_excerpt, 'content' => $p->post_content,
			'yt' => get_post_meta( $id, '_yoast_wpseo_title', true ), 'yd' => get_post_meta( $id, '_yoast_wpseo_metadesc', true ), 'kw' => get_post_meta( $id, '_yoast_wpseo_focuskw', true ) ) ) );
	}
	$up = array( 'ID' => $id, 'post_title' => $v['title'] );
	if ( isset( $v['content'] ) ) { $up['post_content'] = $v['content']; }
	if ( isset( $v['excerpt'] ) ) { $up['post_excerpt'] = $v['excerpt']; }
	kses_remove_filters();
	$r = wp_update_post( wp_slash( $up ), true );
	if ( is_wp_error( $r ) ) { echo "ERR $id " . $r->get_error_message() . "\n"; continue; }
	update_post_meta( $id, '_yoast_wpseo_title', $v['ytitle'] );
	if ( isset( $v['ymeta'] ) ) { update_post_meta( $id, '_yoast_wpseo_metadesc', $v['ymeta'] ); }
	update_post_meta( $id, '_yoast_wpseo_focuskw', $v['kw'] );
	$ix = $rep->find_by_id_and_type( $id, 'post' );
	if ( $ix ) {
		$ix->title = $v['ytitle'];
		if ( isset( $v['ymeta'] ) ) { $ix->description = $v['ymeta']; }
		$ix->breadcrumb_title = $v['title'];
		$ix->save();
	}
	clean_post_cache( $id );
	echo "OK $id " . get_permalink( $id ) . "\n";
}
/* Categoria 65: descripcion (directo a la DB, sin kses) */
global $wpdb;
$term = get_term( 65, 'product_cat' );
if ( ! file_exists( $bk . 'term-65-pre-ronda2.html' ) ) { file_put_contents( $bk . 'term-65-pre-ronda2.html', $term->description ); }
$wpdb->update( $wpdb->term_taxonomy, array( 'description' => $d['cat65']['desc'] ), array( 'term_id' => 65, 'taxonomy' => 'product_cat' ) );
clean_term_cache( 65, 'product_cat' );
echo "OK cat65 desc\n";
/* Categoria 65 (Manga): meta sin promesas que no podemos sostener */
$o = get_option( 'wpseo_taxonomy_meta' );
file_put_contents( $bk . 'wpseo_taxonomy_meta.pre-ronda2.json', wp_json_encode( $o ) );
$t = 'Filtros de mangas y mangas filtrantes | Roca Ingeniería';
$m = 'Filtros de mangas de fabricación propia: a medida con limpieza por pulsos (pulse jet) o línea M de sacudido mecánico, y mangas filtrantes de repuesto.';
foreach ( array( 'wpseo_title', 'wpseo_opengraph-title', 'wpseo_twitter-title' ) as $k ) { $o['product_cat'][65][ $k ] = $t; }
foreach ( array( 'wpseo_desc', 'wpseo_opengraph-description', 'wpseo_twitter-description' ) as $k ) { $o['product_cat'][65][ $k ] = $m; }
update_option( 'wpseo_taxonomy_meta', $o );
$ix = $rep->find_by_id_and_type( 65, 'term' );
if ( $ix ) { $ix->title = $t; $ix->description = $m; $ix->save(); }
if ( function_exists( 'rocket_clean_domain' ) ) { rocket_clean_domain(); }
echo "fin\n";
