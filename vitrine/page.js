"use strict";
/* Lien de téléchargement : la version publiée (appli/latest.json), sinon la version d'essai (appli/essai/latest.json). */
(async () => {
  const lire = async u => {
    try {
      const r = await fetch(u, { cache: "no-store" });
      return r.ok ? await r.json() : null;
    } catch {
      return null;
    }
  };
  const lien = f => f && f.platforms && f.platforms["windows-x86_64"] && f.platforms["windows-x86_64"].url;
  const court = v =>
    String(v)
      .replace(/^(\d+\.\d+)\.0(?=$|-)/, "$1")
      .replace(/-beta\.(\d+)$/, " · essai $1")
      .replace(/-rc\.(\d+)$/, " · version candidate $1");
  let f = await lire("appli/latest.json"),
    essai = false;
  if (!lien(f)) {
    f = await lire("appli/essai/latest.json");
    essai = true;
  }
  const u = lien(f);
  if (!u) return;
  const p = document.getElementById("appliLien");
  p.textContent = "";
  const a = document.createElement("a");
  a.className = "bouton";
  a.href = u;
  a.textContent = "Télécharger Glacis " + court(f.version) + " pour Windows";
  p.append(a);
  if (essai) {
    const s = document.createElement("span");
    s.className = "pastille";
    s.style.margin = "14px 0 0 10px";
    s.textContent = "Version d'essai";
    p.append(s);
  }
})();

/* Mouvements de la page. Sans script, ou en mouvements réduits, tout reste lisible et immobile. */
(() => {
  const calme = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const tous = (s, r = document) => [...r.querySelectorAll(s)];
  const voir = (els, fn, o) => {
    const io = new IntersectionObserver(es => es.forEach(e => fn(e, io)), o);
    els.forEach(e => io.observe(e));
    return io;
  };

  /* apparitions : une fois, quand l'élément entre dans l'écran */
  voir(
    tous("[data-r],[data-ecran],[data-tuiles]"),
    (e, io) => {
      if (e.isIntersecting) {
        e.target.classList.add("vu");
        io.unobserve(e.target);
      }
    },
    { threshold: 0.18, rootMargin: "0px 0px -6% 0px" }
  );
  tous("[data-tuiles] li").forEach((li, i) => li.style.setProperty("--i", i));

  /* films : ils ne jouent que visibles ; bouton pause sur chacun */
  const PAUSE =
    '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="6" y="5" width="4" height="14" rx="1.2"/><rect x="14" y="5" width="4" height="14" rx="1.2"/></svg>';
  const LIRE =
    '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.500v13a1 1 0 0 0 1.500.900l10.500-6.500a1 1 0 0 0 0-1.700L9.500 4.600A1 1 0 0 0 8 5.500z"/></svg>';
  const jouer = v => {
    if (v.dataset.arret || (calme && !v.dataset.voulu)) return;
    if (v.parentElement.classList.contains("pile") && !v.classList.contains("ici")) return;
    const p = v.play();
    if (p) p.catch(() => {});
  };
  tous("video[data-film]").forEach(v => {
    v.controls = false; /* sans script, les commandes du navigateur restent */
    const b = document.createElement("button");
    b.className = "pause";
    b.type = "button";
    const maj = () => {
      const a = v.paused;
      b.innerHTML = a ? LIRE : PAUSE;
      b.setAttribute("aria-label", a ? "Lire l'animation" : "Mettre l'animation en pause");
      b.setAttribute("aria-pressed", String(!!v.dataset.arret));
    };
    b.onclick = () => {
      if (v.paused) {
        delete v.dataset.arret;
        v.dataset.voulu = "1";
        jouer(v);
      } else {
        v.dataset.arret = "1";
        v.pause();
      }
      maj();
    };
    v.addEventListener("play", maj);
    v.addEventListener("pause", maj);
    v.after(b);
    maj();
  });
  voir(
    tous("video[data-film]"),
    e => {
      const v = e.target;
      v.dataset.vu = e.isIntersecting ? "1" : "";
      if (e.isIntersecting && v.closest(".vue:not(.ici)") === null) jouer(v);
      else v.pause();
    },
    { threshold: 0.45 }
  );

  /* la journée : l'image suit le paragraphe qu'on lit */
  tous("[data-defile]").forEach(d => {
    const pas = tous(".pas", d),
      imgs = tous(".pile > img, .pile > video", d);
    voir(
      pas,
      e => {
        if (!e.isIntersecting) return;
        const i = pas.indexOf(e.target);
        pas.forEach((p, k) => p.classList.toggle("ici", k === i));
        imgs.forEach((m, k) => {
          m.classList.toggle("ici", k === i);
          if (m.tagName === "VIDEO") {
            if (k === i) {
              try {
                m.currentTime = 0;
              } catch {}
              jouer(m);
            } else m.pause();
          }
        });
      },
      { rootMargin: "-45% 0px -45% 0px" }
    );
  });

  /* onglets : le choix actif se remplit puis passe au suivant, jusqu'au premier clic */
  tous("[data-onglets]").forEach(z => {
    const ong = tous("[role=tab]", z),
      vues = ong.map(o => document.getElementById(o.getAttribute("aria-controls")));
    let i = 0,
      auto = !calme,
      visible = false,
      minuterie = 0;
    const film = k => vues[k].querySelector("video");
    const montrer = (k, depuisClic) => {
      clearTimeout(minuterie);
      const v0 = film(i);
      if (v0) {
        v0.pause();
      }
      i = k;
      ong.forEach((o, n) => {
        const a = n === k;
        o.setAttribute("aria-selected", String(a));
        o.tabIndex = a ? 0 : -1;
        o.classList.remove("tourne");
      });
      vues.forEach((v, n) => v.classList.toggle("ici", n === k));
      const v = film(k);
      if (v) {
        v.loop = !auto;
        try {
          v.currentTime = 0;
        } catch {}
        if (visible) jouer(v);
      }
      if (auto && visible) lancer();
      if (depuisClic) ong[k].focus();
    };
    const lancer = () => {
      clearTimeout(minuterie);
      const o = ong[i],
        v = film(i);
      const duree = v && isFinite(v.duration) && v.duration ? v.duration : v ? 11 : 6;
      o.style.setProperty("--duree", duree + "s");
      o.classList.remove("tourne");
      void o.offsetWidth;
      o.classList.add("tourne");
      minuterie = setTimeout(() => montrer((i + 1) % ong.length), duree * 1000 + 250);
    };
    ong.forEach((o, n) => {
      o.addEventListener("click", () => {
        auto = false;
        montrer(n, true);
      });
      o.addEventListener("keydown", e => {
        const d = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0;
        if (!d) return;
        e.preventDefault();
        auto = false;
        montrer((n + d + ong.length) % ong.length, true);
      });
    });
    voir(
      [z],
      e => {
        visible = e.isIntersecting;
        const v = film(i);
        if (visible) {
          if (v) {
            v.loop = !auto;
            jouer(v);
          }
          if (auto) lancer();
        } else {
          clearTimeout(minuterie);
          ong[i].classList.remove("tourne");
          if (v) v.pause();
        }
      },
      { threshold: 0.35 }
    );
    tous("video", z).forEach(v =>
      v.addEventListener("loadedmetadata", () => {
        if (auto && visible && v === film(i)) lancer();
      })
    );
  });

  /* en chiffres : chaque nombre compte jusqu'à sa valeur quand le bandeau arrive */
  if (!calme)
    tous(".nombres").forEach(z => {
      const els = tous("[data-compte]", z)
        .map(e => {
          const t = e.textContent.trim(),
            d = (t.split(",")[1] || "").length;
          return { e, t, d, v: parseFloat(t.replace(",", ".")) };
        })
        .filter(x => isFinite(x.v) && x.v > 0);
      voir(
        [z],
        (en, io) => {
          if (!en.isIntersecting) return;
          io.disconnect();
          const t0 = performance.now(),
            D = 1300;
          const pas = t => {
            const k = Math.min(1, (t - t0) / D),
              f = 1 - Math.pow(1 - k, 3);
            els.forEach(x => (x.e.textContent = k < 1 ? (x.v * f).toFixed(x.d).replace(".", ",") : x.t));
            if (k < 1) requestAnimationFrame(pas);
          };
          requestAnimationFrame(pas);
        },
        { threshold: 0.5 }
      );
    });

  /* la barre du haut : le chapitre qu'on lit */
  const liens = tous(".barre nav a"),
    cibles = liens.map(a => document.querySelector(a.getAttribute("href")));
  voir(
    cibles.filter(Boolean),
    e => {
      if (e.isIntersecting) liens.forEach(a => a.classList.toggle("ici", a.getAttribute("href") === "#" + e.target.id));
    },
    { rootMargin: "-40% 0px -55% 0px" }
  );
})();
/* L'ouverture (voir le style « .ouv »). */
/* Le voile : une grille de 64 × 36 mailles que la carte graphique déforme à chaque image. Pas de simulation physique :
   une descente d'ensemble, des vagues qui courent vers l'ourlet, des plis verticaux, une bulle d'air au centre qui se
   dégonfle en dernier ; les bords se collent au tableau les premiers. La lumière vient d'en haut à gauche ; le tissu est
   plus dense là où il penche (comme un vrai voile) ; une ombre portée suit sa hauteur. */
const Voile = canevas => {
  const gl = canevas.getContext("webgl", { premultipliedAlpha: true, antialias: true, alpha: true });
  if (!gl) return null;
  const SOMMETS = `
attribute vec2 aUV;
uniform float uS, uT, uOmbre;
uniform vec4 uRect;   // voile posé : gauche, haut, largeur, hauteur (points de la scène)
uniform vec3 uVue;    // haut du canevas, largeur, hauteur
varying vec3 vN; varying float vZ; varying vec2 vUV;
float sortie(float x){ x = clamp(x, 0., 1.); return 1. - pow(1. - x, 3.); }
vec3 pose(vec2 uv){
  float s = uS, t = uT, u = uv.x, v = uv.y;
  float desc = 1. - sortie(s / .62);                                   // descente d'ensemble : 1 -> 0
  float z0 = 300. * (1. - smoothstep(0., .8, s));                      // il arrive de devant le tableau
  float amp = 1. - smoothstep(.3, 1., s);                              // les mouvements s'éteignent
  float bord = min(min(u, 1. - u), min(v, 1. - v));
  float colle = mix(1., smoothstep(0., .16, bord), smoothstep(.55, .85, s));   // les bords se collent d'abord
  vec2 c = vec2(u - .5, (v - .52) * 1.2);
  float bulle = 170. * exp(-dot(c, c) * 6.) * (1. - smoothstep(.6, 1., s)) * smoothstep(0., .18, bord);
  float vague = 40. * amp * sin(6.2832 * (.9 * v - 1. * t)) * (.3 + .7 * v);                 // une longue ondulation vers l'ourlet
  float plis = amp * (50. * sin(6.2832 * (2.6 * u + .25 * sin(1.3 * t + 1.6 * v)))           // de grands plis verticaux
                    + 12. * sin(6.2832 * (5.4 * u + .8 * v - .4 * t))) * (.4 + .6 * v);
  float ourlet = 170. * (1. - smoothstep(0., .7, s)) * v * v;          // pendant la chute, le bas du voile flotte en avant
  float z = z0 + (bulle + vague + plis + ourlet) * colle;
  float x = uRect.x + u * uRect.z + 24. * amp * sin(6.2832 * (.55 * v + .42 * t)) * v * colle;
  float y = uRect.y + v * uRect.w - desc * uRect.w * 1.14 - 54. * amp * v * v;
  return vec3(x, y, z);
}
void main(){
  vec3 p = pose(aUV);
  vec3 n = normalize(cross(pose(aUV + vec2(.004, 0.)) - p, pose(aUV + vec2(0., .004)) - p));
  if (n.z < 0.) n = -n;
  vN = n; vZ = p.z; vUV = aUV;
  vec3 q = uOmbre > .5 ? vec3(p.x + p.z * .09 + (uOmbre - 3.) * 5., p.y + p.z * .16 + (uOmbre - 3.) * 5., 0.) : p;   // l'ombre tombe sur le tableau (trois passes décalées : bord adouci)
  float k = 2600. / (2600. - q.z);
  vec2 e = vec2(824., 430.) + (q.xy - vec2(824., 430.)) * k;
  gl_Position = vec4(e.x / uVue.y * 2. - 1., 1. - (e.y - uVue.x) / uVue.z * 2., 0., 1.);
}`;
  const PIXELS = `
precision mediump float;
uniform float uOmbreF, uVoit;   // (l'ombre a son propre nom ici : la précision diffère de celle des sommets)
varying vec3 vN; varying float vZ; varying vec2 vUV;
void main(){
  if (uOmbreF > .5){ float a = .045 * smoothstep(0., 90., vZ) * (1. - smoothstep(160., 380., vZ)) * uVoit; gl_FragColor = vec4(vec3(.12, .18, .33) * a, a); return; }   // de loin, presque pas d'ombre
  vec3 n = normalize(vN), L = normalize(vec3(-.5, -.65, .55));
  float d = dot(n, L);                                     // à plat : 0,557
  float brille = pow(max(reflect(-L, n).z, 0.), 24.) * .4;
  vec3 c = mix(vec3(.75, .8, .9), vec3(1.), clamp(.82 + 2.2 * (d - .557), 0., 1.)) + brille * .8;
  float bord = min(min(vUV.x, 1. - vUV.x), min(vUV.y, 1. - vUV.y));
  float ourlet = 1. - smoothstep(0., .007, bord);
  c = mix(c, vec3(.84, .89, .97), ourlet * .6);            // l'ourlet, un peu plus dense
  float a = clamp(.2 + 1.35 * (1. - n.z) + .35 * ourlet, 0., .66) * uVoit;
  gl_FragColor = vec4(min(c, 1.) * a, a);
}`;
  const shader = (type, src) => {
    const s = gl.createShader(type);
    gl.shaderSource(s, src);
    gl.compileShader(s);
    if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s));
    return s;
  };
  const prog = gl.createProgram();
  gl.attachShader(prog, shader(gl.VERTEX_SHADER, SOMMETS));
  gl.attachShader(prog, shader(gl.FRAGMENT_SHADER, PIXELS));
  gl.linkProgram(prog);
  if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(prog));
  gl.useProgram(prog);
  const N = 64,
    M = 36,
    uv = [],
    ind = [];
  for (let j = 0; j <= M; j++) for (let i = 0; i <= N; i++) uv.push(i / N, j / M);
  for (let j = 0; j < M; j++)
    for (let i = 0; i < N; i++) {
      const a = j * (N + 1) + i,
        b = a + 1,
        c = a + N + 1,
        d = c + 1;
      ind.push(a, c, b, b, c, d);
    }
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(uv), gl.STATIC_DRAW);
  gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint16Array(ind), gl.STATIC_DRAW);
  const aUV = gl.getAttribLocation(prog, "aUV");
  gl.enableVertexAttribArray(aUV);
  gl.vertexAttribPointer(aUV, 2, gl.FLOAT, false, 0, 0);
  const U = {};
  for (const nom of ["uS", "uT", "uOmbre", "uOmbreF", "uRect", "uVue", "uVoit"])
    U[nom] = gl.getUniformLocation(prog, nom);
  gl.uniform4f(U.uRect, 34, 27, 1580, 894); // le voile posé déborde de 6 points autour de l'écran de Glacis
  gl.uniform3f(U.uVue, -260, 1648, 1260); // le canevas : 260 points au-dessus du tableau, 1648 × 1260
  gl.enable(gl.BLEND);
  gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
  gl.clearColor(0, 0, 0, 0);
  return {
    dessiner(s, t) {
      gl.viewport(0, 0, canevas.width, canevas.height);
      gl.clear(gl.COLOR_BUFFER_BIT);
      gl.uniform1f(U.uS, s);
      gl.uniform1f(U.uT, t);
      gl.uniform1f(U.uVoit, Math.min(1, s / 0.06));
      gl.uniform1f(U.uOmbreF, 1);
      for (const o of [1, 2, 3]) {
        gl.uniform1f(U.uOmbre, o * 2 - 1);
        gl.drawElements(gl.TRIANGLES, ind.length, gl.UNSIGNED_SHORT, 0);
      } // uOmbre = 1, 3, 5 : décalages de -10, 0 et +10 points
      gl.uniform1f(U.uOmbre, 0);
      gl.uniform1f(U.uOmbreF, 0);
      gl.drawElements(gl.TRIANGLES, ind.length, gl.UNSIGNED_SHORT, 0);
    },
  };
};

(() => {
  const cadre = document.getElementById("ouvCadre");
  if (!cadre) return;
  const plan = document.getElementById("ouvPlan"),
    ecran = document.getElementById("ouvEcran");
  const canevas = document.getElementById("ouvVoile"),
    film = document.getElementById("ouvFilm"),
    bouton = document.getElementById("ouvPause");
  const calme = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const PAUSE =
    '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="6" y="5" width="4" height="14" rx="1.2"/><rect x="14" y="5" width="4" height="14" rx="1.2"/></svg>';
  const LIRE =
    '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.5v13a1 1 0 0 0 1.5.9l10.5-6.5a1 1 0 0 0 0-1.7L9.5 4.6A1 1 0 0 0 8 5.5z"/></svg>';
  film.controls = false; // sans script, les commandes du navigateur restent
  let voile = null;
  try {
    voile = Voile(canevas);
  } catch (e) {
    console.warn(e);
  }
  if (!voile) {
    cadre.classList.add("sansGL");
    canevas.hidden = true;
  }
  /* l'accroche au tableau : « Tout ce qu'il faut au tableau, » s'écrit, le voile tombe (DEBUT, pendant DUREE), et
     « en un Glacis. » arrive quand il se pose (data-accroche="deux", choix de Franck du 21 novembre 2026) ; avec
     data-accroche="avant", les deux lignes s'écrivent avant que le voile tombe */
  const DUREE = 3000;
  let DEBUT = 2300;
  let depart = 0,
    image = 0,
    minuteries = [];
  const dessiner = (s, t) => {
    if (voile) voile.dessiner(s, t);
  };
  const ajuste = () => {
    const k = cadre.clientWidth / 1648,
      r = Math.min(devicePixelRatio || 1, 2);
    plan.style.transform = "scale(" + k + ")";
    canevas.width = Math.max(1, Math.round(1648 * k * r));
    canevas.height = Math.max(1, Math.round(1260 * k * r));
    if (!cadre.classList.contains("joue")) dessiner(cadre.classList.contains("fini") ? 1 : 0, 0);
  };
  new ResizeObserver(ajuste).observe(cadre);
  const boucle = maintenant => {
    const ms = maintenant - depart - DEBUT,
      s = Math.min(1, Math.max(0, ms / DUREE));
    dessiner(s, Math.max(0, ms) / 1000);
    if (s < 1 && cadre.classList.contains("joue")) image = requestAnimationFrame(boucle);
  };
  const etat = enCours => {
    cadre.classList.toggle("film", enCours);
    cadre.classList.toggle("arret", !enCours);
    bouton.innerHTML = enCours ? PAUSE : LIRE;
  };
  const lire = () => {
    etat(true);
    const p = film.play();
    if (p) p.catch(() => etat(false));
  };
  const suite = () => {
    // le voile posé, Glacis imprimé dessus : le film démarre
    if (!cadre.classList.contains("joue")) return;
    minuteries.forEach(clearTimeout);
    cancelAnimationFrame(image);
    cadre.classList.replace("joue", "fini");
    dessiner(1, 0);
    lire();
  };
  ecran.addEventListener("animationend", e => {
    if (e.target === ecran && e.animationName === "ouvPrend") suite();
  });
  film.addEventListener("timeupdate", () => cadre.classList.toggle("suite", film.currentTime > 3));
  film.addEventListener("ended", () => etat(false));
  const jouer = () => {
    film.pause();
    try {
      film.currentTime = 0;
    } catch (e) {}
    minuteries.forEach(clearTimeout);
    cancelAnimationFrame(image);
    cadre.classList.remove("joue", "fini", "film", "arret", "suite", "a1", "a2", "a3");
    void cadre.offsetWidth;
    if (calme) {
      cadre.classList.add("fini");
      dessiner(1, 0);
      etat(false);
      return;
    } // mouvements réduits : le voile est déjà posé
    const deux = cadre.dataset.accroche === "deux";
    DEBUT = deux ? 1500 : 2300; // le voile tombe de DEBUT à DEBUT + DUREE
    const PREND = deux ? DEBUT + DUREE + 1300 : DEBUT + DUREE + 300; // Glacis s'imprime sur le voile posé
    cadre.style.setProperty("--debut", DEBUT + "ms");
    cadre.style.setProperty("--prend", PREND + "ms");
    cadre.classList.add("joue");
    depart = performance.now();
    image = requestAnimationFrame(boucle);
    minuteries = [
      setTimeout(() => cadre.classList.add("a1"), 300),
      setTimeout(() => cadre.classList.add("a2"), deux ? DEBUT + DUREE - 600 : 1250),
      setTimeout(() => cadre.classList.add("a3"), PREND - 650),
      setTimeout(suite, PREND + 2100),
    ]; // filet : la suite vient même si un évènement manque
  };
  bouton.addEventListener("click", () => {
    if (film.paused) {
      if (film.ended) film.currentTime = 0;
      lire();
    } else {
      film.pause();
      etat(false);
    }
  });
  document.getElementById("ouvRejouer").addEventListener("click", jouer);
  ajuste();
  (document.fonts
    ? Promise.race([document.fonts.ready, new Promise(r => setTimeout(r, 1500))])
    : Promise.resolve()
  ).then(jouer);
})();
