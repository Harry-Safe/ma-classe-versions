/* Lien de téléchargement : la version publiée (appli/latest.json), sinon la version bêta (appli/essai/latest.json). */
(async () => {
  // Lit une fiche JSON ; rend null si elle manque ou si le réseau échoue (le lien du texte reste alors).
  const lireFiche = async adresse => {
    try {
      const reponse = await fetch(adresse, { cache: "no-store" });
      return reponse.ok ? await reponse.json() : null;
    } catch {
      return null;
    }
  };
  const adresseWindows = fiche =>
    fiche && fiche.platforms && fiche.platforms["windows-x86_64"] && fiche.platforms["windows-x86_64"].url;
  // « 6.0.0-beta.30 » s'affiche « 6.0 · bêta 30 » (même règle que outils/regles.py, version_courte)
  const versionCourte = version =>
    String(version)
      .replace(/^(\d+\.\d+)\.0(?=$|-)/, "$1")
      .replace(/-beta\.(\d+)$/, " · bêta $1")
      .replace(/-rc\.(\d+)$/, " · version candidate $1");
  let fiche = await lireFiche("appli/latest.json"),
    estBeta = false;
  if (!adresseWindows(fiche)) {
    fiche = await lireFiche("appli/essai/latest.json");
    estBeta = true;
  }
  const adresse = adresseWindows(fiche);
  if (!adresse) return;
  const zoneDuLien = document.getElementById("appliLien");
  zoneDuLien.textContent = "";
  const lien = document.createElement("a");
  lien.className = "bouton";
  lien.href = adresse;
  lien.textContent = "Télécharger Glacis " + versionCourte(fiche.version) + " pour Windows";
  zoneDuLien.append(lien);
  if (estBeta) {
    const pastille = document.createElement("span");
    pastille.className = "pastille";
    pastille.style.margin = "14px 0 0 10px";
    pastille.textContent = "Version bêta";
    zoneDuLien.append(pastille);
  }
})();

/* Mouvements de la page. Sans script, ou en mouvements réduits, tout reste lisible et immobile. */
(() => {
  const mouvementsReduits = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const tous = (selecteur, racine = document) => [...racine.querySelectorAll(selecteur)];
  // Appelle `quandVu(entree, observateur)` chaque fois qu'un des éléments entre ou sort de l'écran.
  const observerLaVue = (elements, quandVu, options) => {
    const observateur = new IntersectionObserver(
      entrees => entrees.forEach(entree => quandVu(entree, observateur)),
      options
    );
    elements.forEach(element => observateur.observe(element));
    return observateur;
  };

  /* apparitions : une fois, quand l'élément entre dans l'écran */
  observerLaVue(
    tous("[data-r],[data-ecran],[data-tuiles]"),
    (entree, observateur) => {
      if (entree.isIntersecting) {
        entree.target.classList.add("apparu");
        observateur.unobserve(entree.target);
      }
    },
    { threshold: 0.18, rootMargin: "0px 0px -6% 0px" }
  );
  tous("[data-tuiles] li").forEach((tuile, rang) => tuile.style.setProperty("--i", rang));

  /* films : ils ne jouent que visibles ; bouton pause sur chacun */
  const ICONE_PAUSE =
    '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="6" y="5" width="4" height="14" rx="1.2"/><rect x="14" y="5" width="4" height="14" rx="1.2"/></svg>';
  const ICONE_LIRE =
    '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.500v13a1 1 0 0 0 1.500.900l10.500-6.500a1 1 0 0 0 0-1.700L9.500 4.600A1 1 0 0 0 8 5.500z"/></svg>';
  // Lance un film, sauf s'il a été mis en pause à la main, si les mouvements sont réduits (il attend alors un clic), ou
  // s'il est dans une pile d'images et n'est pas celui qu'on regarde.
  const jouerFilm = film => {
    if (film.dataset.arret || (mouvementsReduits && !film.dataset.voulu)) return;
    if (film.parentElement.classList.contains("pile") && !film.classList.contains("ici")) return;
    const lecture = film.play();
    if (lecture) lecture.catch(() => {});
  };
  tous("video[data-film]").forEach(film => {
    film.controls = false; /* sans script, les commandes du navigateur restent */
    const boutonPause = document.createElement("button");
    boutonPause.className = "pause";
    boutonPause.type = "button";
    // Remet l'icône et le nom du bouton d'accord avec l'état du film.
    const majBouton = () => {
      const enPause = film.paused;
      boutonPause.innerHTML = enPause ? ICONE_LIRE : ICONE_PAUSE;
      boutonPause.setAttribute("aria-label", enPause ? "Lire l'animation" : "Mettre l'animation en pause");
      boutonPause.setAttribute("aria-pressed", String(!!film.dataset.arret));
    };
    boutonPause.onclick = () => {
      if (film.paused) {
        delete film.dataset.arret;
        film.dataset.voulu = "1";
        jouerFilm(film);
      } else {
        film.dataset.arret = "1";
        film.pause();
      }
      majBouton();
    };
    film.addEventListener("play", majBouton);
    film.addEventListener("pause", majBouton);
    film.after(boutonPause);
    majBouton();
  });
  observerLaVue(
    tous("video[data-film]"),
    entree => {
      const film = entree.target;
      film.dataset.vu = entree.isIntersecting ? "1" : "";
      if (entree.isIntersecting && film.closest(".vue:not(.ici)") === null) jouerFilm(film);
      else film.pause();
    },
    { threshold: 0.45 }
  );

  /* la journée : l'image suit le paragraphe qu'on lit */
  tous("[data-defile]").forEach(defilement => {
    const paragraphes = tous(".pas", defilement),
      images = tous(".pile > img, .pile > video", defilement);
    observerLaVue(
      paragraphes,
      entree => {
        if (!entree.isIntersecting) return;
        const rangLu = paragraphes.indexOf(entree.target);
        paragraphes.forEach((paragraphe, rang) => paragraphe.classList.toggle("ici", rang === rangLu));
        images.forEach((image, rang) => {
          image.classList.toggle("ici", rang === rangLu);
          if (image.tagName === "VIDEO") {
            if (rang === rangLu) {
              try {
                image.currentTime = 0;
              } catch {}
              jouerFilm(image);
            } else image.pause();
          }
        });
      },
      { rootMargin: "-45% 0px -45% 0px" }
    );
  });

  /* onglets : le choix actif se remplit puis passe au suivant, jusqu'au premier clic */
  tous("[data-onglets]").forEach(groupe => {
    const onglets = tous("[role=tab]", groupe),
      volets = onglets.map(onglet => document.getElementById(onglet.getAttribute("aria-controls")));
    let rangActif = 0,
      enRotation = !mouvementsReduits,
      estVisible = false,
      minuterie = 0;
    const filmDuVolet = rang => volets[rang].querySelector("video");
    // Affiche le volet `rang` ; `depuisClic` : le focus suit (clavier), sinon rien ne bouge d'autre.
    const montrerVolet = (rang, depuisClic) => {
      clearTimeout(minuterie);
      const filmQuitte = filmDuVolet(rangActif);
      if (filmQuitte) {
        filmQuitte.pause();
      }
      rangActif = rang;
      onglets.forEach((onglet, autreRang) => {
        const estChoisi = autreRang === rang;
        onglet.setAttribute("aria-selected", String(estChoisi));
        onglet.tabIndex = estChoisi ? 0 : -1;
        onglet.classList.remove("tourne");
      });
      volets.forEach((volet, autreRang) => volet.classList.toggle("ici", autreRang === rang));
      const film = filmDuVolet(rang);
      if (film) {
        film.loop = !enRotation;
        try {
          film.currentTime = 0;
        } catch {}
        if (estVisible) jouerFilm(film);
      }
      if (enRotation && estVisible) lancerLaRotation();
      if (depuisClic) onglets[rang].focus();
    };
    // Remplit le témoin de l'onglet actif pendant la durée de son film, puis passe au suivant.
    const lancerLaRotation = () => {
      clearTimeout(minuterie);
      const onglet = onglets[rangActif],
        film = filmDuVolet(rangActif);
      const duree = film && isFinite(film.duration) && film.duration ? film.duration : film ? 11 : 6;
      onglet.style.setProperty("--duree", duree + "s");
      onglet.classList.remove("tourne");
      void onglet.offsetWidth; // pour que l'animation reparte à zéro
      onglet.classList.add("tourne");
      minuterie = setTimeout(() => montrerVolet((rangActif + 1) % onglets.length), duree * 1000 + 250);
    };
    onglets.forEach((onglet, rang) => {
      onglet.addEventListener("click", () => {
        enRotation = false;
        montrerVolet(rang, true);
      });
      onglet.addEventListener("keydown", evenement => {
        const sens = evenement.key === "ArrowRight" ? 1 : evenement.key === "ArrowLeft" ? -1 : 0;
        if (!sens) return;
        evenement.preventDefault();
        enRotation = false;
        montrerVolet((rang + sens + onglets.length) % onglets.length, true);
      });
    });
    observerLaVue(
      [groupe],
      entree => {
        estVisible = entree.isIntersecting;
        const film = filmDuVolet(rangActif);
        if (estVisible) {
          if (film) {
            film.loop = !enRotation;
            jouerFilm(film);
          }
          if (enRotation) lancerLaRotation();
        } else {
          clearTimeout(minuterie);
          onglets[rangActif].classList.remove("tourne");
          if (film) film.pause();
        }
      },
      { threshold: 0.35 }
    );
    tous("video", groupe).forEach(film =>
      film.addEventListener("loadedmetadata", () => {
        if (enRotation && estVisible && film === filmDuVolet(rangActif)) lancerLaRotation();
      })
    );
  });

  /* en chiffres : chaque nombre compte jusqu'à sa valeur quand le bandeau arrive */
  if (!mouvementsReduits)
    tous(".nombres").forEach(bandeau => {
      const nombres = tous("[data-compte]", bandeau)
        .map(element => {
          const texte = element.textContent.trim(),
            decimales = (texte.split(",")[1] || "").length;
          return { element, texte, decimales, valeur: parseFloat(texte.replace(",", ".")) };
        })
        .filter(nombre => isFinite(nombre.valeur) && nombre.valeur > 0);
      observerLaVue(
        [bandeau],
        (entree, observateur) => {
          if (!entree.isIntersecting) return;
          observateur.disconnect();
          const debut = performance.now(),
            DUREE_DU_COMPTE = 1300;
          // À chaque image : la valeur affichée monte en ralentissant (courbe en cube) jusqu'au texte d'origine.
          const avancer = maintenant => {
            const avancement = Math.min(1, (maintenant - debut) / DUREE_DU_COMPTE),
              progression = 1 - Math.pow(1 - avancement, 3);
            nombres.forEach(
              nombre =>
                (nombre.element.textContent =
                  avancement < 1
                    ? (nombre.valeur * progression).toFixed(nombre.decimales).replace(".", ",")
                    : nombre.texte)
            );
            if (avancement < 1) requestAnimationFrame(avancer);
          };
          requestAnimationFrame(avancer);
        },
        { threshold: 0.5 }
      );
    });

  /* la barre du haut : le chapitre qu'on lit */
  const liens = tous(".barre nav a"),
    chapitres = liens.map(lien => document.querySelector(lien.getAttribute("href")));
  observerLaVue(
    chapitres.filter(Boolean),
    entree => {
      if (entree.isIntersecting)
        liens.forEach(lien => lien.classList.toggle("ici", lien.getAttribute("href") === "#" + entree.target.id));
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
