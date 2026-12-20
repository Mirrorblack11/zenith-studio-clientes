// Import from the project's client bundle. Pass the existing GSAP instance.
export function mountChapter({ root, gsap, ScrollTrigger, draw, still, distance = 1.4 }) {
  if (!root || typeof draw !== "function" || typeof still !== "function") {
    throw new TypeError("root, draw(progress) and still() required");
  }
  gsap.registerPlugin(ScrollTrigger);
  const mm = gsap.matchMedia();
  let active = true;
  mm.add({
    desktop: "(min-width: 900px)",
    compact: "(max-width: 899px)",
    reduced: "(prefers-reduced-motion: reduce)",
    all: "all"
  }, ({ conditions }) => {
    if (conditions.reduced || !conditions.desktop) {
      still();
      return;
    }
    const playhead = { p: 0 };
    draw(0);
    gsap.to(playhead, {
      p: 1, duration: 1, ease: "none",
      onUpdate: () => draw(playhead.p),
      scrollTrigger: {
        trigger: root, pin: true, scrub: true, start: "top top",
        end: () => "+=" + Math.ceil(root.clientHeight * distance),
        invalidateOnRefresh: true
      }
    });
    return () => still();
  }, root);
  const refresh = () => { if (active) ScrollTrigger.refresh(); };
  root.ownerDocument?.fonts?.ready?.then(refresh);
  return {
    refresh,
    destroy() {
      if (!active) return;
      active = false;
      mm.revert();
      still();
    }
  };
}
