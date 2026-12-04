/* Notchify — animations (GSAP + ScrollTrigger) */
(function () {
  if (!window.gsap) return;
  var gsap = window.gsap;
  gsap.registerPlugin(window.ScrollTrigger);

  var mm = gsap.matchMedia();

  mm.add("(prefers-reduced-motion: no-preference)", function () {
    // Intro du hero
    var tl = gsap.timeline({ defaults: { ease: "power3.out" } });
    tl.from(".hero-icon", { y: -30, scale: 0.6, opacity: 0, duration: 0.9, ease: "back.out(1.8)" })
      .from(".js-hero:not(.hero-icon)", { y: 26, opacity: 0, duration: 0.7, stagger: 0.08 }, "-=0.5")
      .from(".js-screen", { y: 70, opacity: 0, scale: 0.94, duration: 1.1, ease: "expo.out" }, "-=0.35")
      .from(".js-pill", { y: 24, opacity: 0, duration: 0.6, stagger: 0.1 }, "-=0.7");

    // Icône qui flotte doucement
    gsap.to(".hero-icon", { y: -6, duration: 2.4, ease: "sine.inOut", yoyo: true, repeat: -1, delay: 1.2 });

    // L'écran se redresse au défilement
    gsap.fromTo(".js-screen",
      { rotationX: 10, transformPerspective: 1200, transformOrigin: "50% 0%" },
      { rotationX: 0, ease: "none",
        scrollTrigger: { trigger: ".js-screen", start: "top 85%", end: "top 25%", scrub: true } });

    // Titres de sections
    gsap.utils.toArray(".js-reveal").forEach(function (el) {
      gsap.from(el, { y: 36, opacity: 0, duration: 0.8, ease: "power3.out",
        scrollTrigger: { trigger: el, start: "top 88%" } });
    });

    // Tuiles du bento : apparition + léger zoom de la capture
    gsap.set(".js-tile", { y: 50, opacity: 0 });
    ScrollTrigger.batch(".js-tile", {
      start: "top 88%",
      onEnter: function (els) { gsap.to(els, { y: 0, opacity: 1, duration: 0.9, stagger: 0.12, ease: "power3.out" }); }
    });
    gsap.utils.toArray(".tile-media img").forEach(function (img) {
      gsap.fromTo(img, { scale: 1.08 }, { scale: 1, ease: "none",
        scrollTrigger: { trigger: img, start: "top bottom", end: "bottom 60%", scrub: true } });
    });

    // Petites cartes, FAQ, confiance
    gsap.set(".js-mini", { y: 24, opacity: 0 });
    ScrollTrigger.batch(".js-mini", {
      start: "top 92%",
      onEnter: function (els) { gsap.to(els, { y: 0, opacity: 1, duration: 0.6, stagger: 0.06, ease: "power2.out" }); }
    });

    // Compagnon
    gsap.from(".js-comp", { x: 80, rotation: 2, opacity: 0, duration: 1, ease: "expo.out",
      scrollTrigger: { trigger: ".js-comp", start: "top 85%" } });

    // Effet de survol « ressort » sur les tuiles
    gsap.utils.toArray(".js-tile, .js-pill").forEach(function (el) {
      el.addEventListener("mouseenter", function () { gsap.to(el, { y: -4, duration: 0.4, ease: "back.out(3)" }); });
      el.addEventListener("mouseleave", function () { gsap.to(el, { y: 0, duration: 0.5, ease: "power3.out" }); });
    });
  });

  // Changement de langue : fondu léger puis recalcul des positions
  document.addEventListener("notchify:lang", function () {
    gsap.fromTo("main", { opacity: 0.35 }, { opacity: 1, duration: 0.45, ease: "power2.out" });
    ScrollTrigger.refresh();
  });
})();
