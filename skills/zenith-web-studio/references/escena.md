# Una escena, un reloj

## Plantilla de dirección

| Avance | Qué vemos | Qué entiende la persona | Técnica |
|---|---|---|---|
| 0–18 % | Producto completo, título y siguiente acción | Qué ofrecés | Sin espera por JS; póster ya encuadrado |
| 18–42 % | Un objeto rota hasta revelar un detalle | Cómo se usa | Una interpolación de cámara y escala |
| 42–70 % | Cámara quieta, detalle operativo | Qué resuelve | Cambio de estado, no otra entrada de título |
| 70–88 % | Resultado, cifra verificable o ejemplo señalado | Qué cambió | Contraste antes/después con foco estable |
| 88–100 % | Salida a evidencia y CTA convencional | Qué hacer | Soltar el pin, volver al flujo normal |

Ejemplo sin 3D: secuencia de tres fotos con la misma perspectiva del producto; transición por máscara y una mano que realmente lo usa. Ejemplo con 3D: plano general del modelo, giro hacia su conector y sesión de carga, sin superponer gráficos al conector. Versión compacta: tres planos estáticos en flujo vertical, sin pin. Para una animación 2D de un producto, no fuerces una malla 3D.

## Integración

- Copiá `assets/chapter.mjs` solo si encaja. Referencias: [ScrollTrigger](https://gsap.com/docs/v3/Plugins/ScrollTrigger/) y [matchMedia](https://gsap.com/docs/v3/GSAP/gsap.matchMedia()/). El contenedor `root` es estable con altura reservada; solo se animan hijos decorativos. Sin padres con transform ni un segundo contenedor que capture el scroll. Pin solo en escritorio con espacio útil y sin controles que queden ocultos. Para texto largo, quitá el pin.
- Montá en cliente tras conocer dimensiones. Pasá `draw(p)` puro y reversible (0 a 1), nunca sumes ángulos por frame. `still()` restaura CSS y elige un encuadre estático legible. Los estilos imperativos ajenos a GSAP se limpian en esa función. Ejemplo:

```js
const chapter = mountChapter({
  root, gsap, ScrollTrigger,
  draw(p) {
    const z = Math.max(0, Math.min(1, (p - 0.18) / 0.24));
    product.rotation.y = -0.4 + 1.1 * z * z * (3 - 2 * z);
    renderer.render(scene, camera);
  },
  still() {
    product.rotation.y = 0;
    renderer.render(scene, camera);
  }
});
// Cuando cambie el layout: chapter.refresh(); al desmontar: chapter.destroy();
```

- React: una sola instancia por montaje, devolvé limpieza en `useGSAP` o efecto de cliente, verificá doble montaje en desarrollo. Nada de `killAll`, limpieza global ni cambios de ticker ajenos. No corras un segundo bucle si R3F ya renderiza; invalidá en modo bajo demanda.
- Render a demanda para escenas de scroll; pausá RAF si queda fuera del viewport. Limitá DPR inicial, por ejemplo 1,5, y bajalo con mediciones. Liberá geometrías, texturas, materiales, controles, listeners y render targets propios. Evitá instanciar por frame. Una luz bien colocada suele rendir más que sumar bloom. Priorizá el recurso visible, diferí HDR y modelos, comprimí en una copia y compará en el equipo objetivo.
- Si la idea exige secuencia de fotogramas, precargá una ventana alrededor del índice, descartá pedidos obsoletos, limitá memoria y conservá el último frame completo. No esperes toda la secuencia para mostrar la página.

## Pruebas antes de entregar

1. Playwright: 360×800, 390×844, 768×1024 y 1440×900. Cargar directo y por ancla, redimensionar, volver atrás, recargar a mitad de camino. Comprobar que no aparece scroll horizontal ni texto fuera del área útil.
2. Capturar inicio, 25 %, 50 %, 75 % y final de cada capítulo, luego volver. Esperar fuentes y frames estables. Comparar recorte del canvas (sin textos superpuestos) por dispersión de luminancia y por píxeles que cambian. Un fondo plano o un loader en todas las capturas no prueba funcionamiento. Revisar visualmente los estados clave.
3. Probar teclado, touch, movimiento reducido desde el arranque y cambiado en vivo, sin WebGL y con error de recurso. La CTA y toda la información deben seguir accesibles. Confirmar foco y no despachar pagos, mensajes ni leads reales.
4. Medir un recorrido en Performance: cuadros lentos, layout, memoria, red y renders fuera de pantalla. Quitar postproceso antes de sacrificar legibilidad. Repetir tras navegar tres veces; verificar que no se acumulen triggers o canvas. Informar entorno y resultados medidos, no una calificación inventada.
