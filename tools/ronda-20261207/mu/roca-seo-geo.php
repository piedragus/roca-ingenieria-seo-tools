<?php
/**
 * Plugin Name: Roca - SEO/GEO: descripción de categoría en HTML, FAQPage, Product y alt de carrusel
 * Description: 1) La descripción de las categorías de producto se imprime en el HTML (antes la insertaba un snippet de WPCode por JS, invisible para crawlers de IA que no ejecutan JS); un JS mínimo solo la mueve debajo de la grilla. 2) FAQPage en el grafo de Yoast, leído de la sección "Preguntas frecuentes" (h3 + p) del contenido o de la descripción de la categoría. 3) Product para las fichas sin Product (sin precio: se cotiza). 4) alt a las imágenes del carrusel global (dica) que no lo tienen. Agregado 2026-12-07. Para revertir: borrar este archivo y reactivar el snippet WPCode 26865.
 */
if ( ! defined( 'ABSPATH' ) ) { exit; }

/* 1. Descripción de categoría en el HTML. */
add_action( 'wp_footer', function () {
	if ( ! function_exists( 'is_product_category' ) || ! is_product_category() ) { return; }
	$term = get_queried_object();
	if ( ! $term || empty( $term->description ) ) { return; }
	$desc = wpautop( wp_kses_post( $term->description ) );
	$desc = str_replace( array( '<h1', '</h1>' ), array( '<h2', '</h2>' ), $desc );
	echo '<div id="roca-cat-desc" class="roca-category-description" style="margin-top:30px">' . $desc . '</div>';
	echo "<script>document.addEventListener('DOMContentLoaded',function(){var s=document.querySelector('.et_pb_shop'),d=document.getElementById('roca-cat-desc');if(s&&d){s.parentNode.insertBefore(d,s.nextSibling);}});</script>";
}, 20 );

/* Extrae pares pregunta/respuesta de la sección "Preguntas frecuentes". */
function roca_geo_faq_pares( $html ) {
	$i = stripos( $html, 'Preguntas frecuentes' );
	if ( false === $i ) { return array(); }
	$sec = substr( $html, $i );
	$fin = strpos( $sec, '<h2', 10 );
	if ( false !== $fin ) { $sec = substr( $sec, 0, $fin ); }
	preg_match_all( '~<h3[^>]*>(.*?)</h3>\s*(?:<p[^>]*>)?(.*?)</p>~s', $sec, $m, PREG_SET_ORDER );
	$out = array();
	foreach ( $m as $p ) {
		$q = trim( wp_strip_all_tags( $p[1] ) );
		$a = trim( preg_replace( '~\s+~', ' ', wp_strip_all_tags( $p[2] ) ) );
		if ( $q && $a && '?' === substr( $q, -1 ) ) { $out[] = array( $q, $a ); }
	}
	return $out;
}

add_filter( 'wpseo_schema_graph', function ( $graph, $context ) {
	$html = '';
	$url  = '';
	if ( is_singular( array( 'product', 'page', 'post' ) ) ) {
		$id   = get_queried_object_id();
		$html = get_post_field( 'post_content', $id );
		$url  = get_permalink( $id );
	} elseif ( function_exists( 'is_product_category' ) && is_product_category() ) {
		$t    = get_queried_object();
		$html = $t ? $t->description : '';
		$url  = $t ? get_term_link( $t ) : '';
	}
	/* 2. FAQPage. */
	$pares = $html ? roca_geo_faq_pares( $html ) : array();
	if ( count( $pares ) >= 2 && $url ) {
		$ents = array();
		foreach ( $pares as $p ) {
			$ents[] = array( '@type' => 'Question', 'name' => $p[0], 'acceptedAnswer' => array( '@type' => 'Answer', 'text' => $p[1] ) );
		}
		$graph[] = array( '@type' => 'FAQPage', '@id' => $url . '#faq', 'isPartOf' => array( '@id' => $url ), 'mainEntity' => $ents );
	}
	/* 3. Product para fichas sin Product propio. DESACTIVADO 2026-12-08: Search Console marca error crítico
	 * "Debe especificarse offers, review o aggregateRating" (Fragmentos de productos) y estas fichas no tienen precio.
	 * Reactivar solo si se cargan precios: define( 'ROCA_PRODUCT_SIN_PRECIO', true ). */
	if ( defined( 'ROCA_PRODUCT_SIN_PRECIO' ) && ROCA_PRODUCT_SIN_PRECIO && is_singular( 'product' ) ) {
		$id  = get_queried_object_id();
		$ya  = function_exists( 'roca_granalla_ids' ) && isset( roca_granalla_ids()[ $id ] ); /* granalla: Product con precio lo agrega roca-seo-schema.php */
		foreach ( $graph as $n ) {
			$t = isset( $n['@type'] ) ? (array) $n['@type'] : array();
			if ( in_array( 'Product', $t, true ) ) { $ya = true; break; }
		}
		if ( ! $ya ) {
			$desc = get_post_meta( $id, '_yoast_wpseo_metadesc', true );
			if ( ! $desc ) { $desc = wp_strip_all_tags( get_post_field( 'post_excerpt', $id ) ); }
			$cats = wp_get_post_terms( $id, 'product_cat', array( 'fields' => 'names' ) );
			$node = array(
				'@type'            => 'Product',
				'@id'              => get_permalink( $id ) . '#product',
				'name'             => wp_strip_all_tags( get_the_title( $id ) ),
				'url'              => get_permalink( $id ),
				'description'      => $desc,
				'brand'            => array( '@type' => 'Brand', 'name' => 'Roca Ingeniería' ),
				'manufacturer'     => array( '@id' => home_url( '/#organization' ) ),
				'mainEntityOfPage' => array( '@id' => get_permalink( $id ) ),
			);
			if ( $cats && ! is_wp_error( $cats ) ) { $node['category'] = $cats[0]; }
			$img = get_the_post_thumbnail_url( $id, 'full' );
			if ( $img ) { $node['image'] = $img; }
			$graph[] = $node;
		}
	}
	return $graph;
}, 20, 2 );

/* 4. alt del carrusel global. */
add_action( 'template_redirect', function () {
	if ( is_admin() || wp_doing_ajax() ) { return; }
	ob_start( function ( $html ) {
		return preg_replace_callback( '~<img\b[^>]*class="dica-item-image"[^>]*>~', function ( $m ) {
			$tag = $m[0];
			if ( ! preg_match( '~\salt=""~', $tag ) ) { return $tag; }
			$src = '';
			if ( preg_match( '~(?:data-lazy-src|src)="(https?://[^"]+)"~', $tag, $s ) ) { $src = $s[1]; }
			if ( ! $src ) { return $tag; }
			$id  = attachment_url_to_postid( preg_replace( '~-\d+x\d+(?=\.\w+$)~', '', $src ) );
			$alt = $id ? get_post_meta( $id, '_wp_attachment_image_alt', true ) : '';
			if ( ! $alt ) {
				$alt = ucfirst( trim( preg_replace( '~[-_]+~', ' ', preg_replace( '~(-\d+)?\.\w+$~', '', basename( $src ) ) ) ) );
			}
			return preg_replace( '~\salt=""~', ' alt="' . esc_attr( $alt ) . '"', $tag, 1 );
		}, $html );
	} );
}, 1 );
