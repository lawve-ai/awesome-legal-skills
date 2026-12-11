// Module « mode navigateur » de l'archéologue Gallica.
//
// À exécuter TEL QUEL avec l'outil JavaScript du navigateur (navigateur intégré
// de l'application Claude, ou Claude in Chrome), dans un onglet ouvert sur
// une page de gallica.bnf.fr. Il installe window.GA, qui reprend les commandes
// de gallica_client.py et renvoie le même JSON. Les requêtes partent alors du
// navigateur de l'utilisateur, que Cloudflare laisse passer.
//
// Ensuite, dans les appels suivants (l'objet reste en mémoire tant que
// l'onglet n'est pas rechargé) :
//   await GA.diagnostic()
//   await GA.recherche({mots: "abus du droit", champ: "titre", exact: true,
//                       type: "monographie", de: 1890, a: 1939, max: 20})
//   await GA.periodique("Revue trimestrielle de droit civil")
//   await GA.annees("cb343809326")
//   await GA.fascicules("cb343809326", 1902)
//   await GA.feuilleter("cb34363188x", "abus du droit", {de: 1900, a: 1906})
//   await GA.chercher("bpt6k30490044", "abus du droit")
//   await GA.texte("bpt6k30490044", "123-125")
//   await GA.pages("bpt6k30490044", [123, 852])
//   await GA.notice("bpt6k30490044")
//   GA.cql('dc.creator all "Josserand"', {max: 30})   // CQL libre

(() => {
  if (!/(^|\.)gallica\.bnf\.fr$/.test(location.hostname)) {
    return "Ouvrir d'abord une page de gallica.bnf.fr dans cet onglet "
         + "(par ex. https://gallica.bnf.fr/SRU?operation=searchRetrieve&version=1.2&query=dc.title%20all%20%22droit%22&maximumRecords=1).";
  }
  const BASE = "https://gallica.bnf.fr";
  const PAUSE = 1500;              // ms minimum entre deux requêtes
  const DC = "http://purl.org/dc/elements/1.1/";
  let dernier = 0;
  const dormir = ms => new Promise(r => setTimeout(r, ms));

  class ErreurGallica extends Error {
    constructor(message, cause, fix) { super(message); this.cause = cause; this.fix = fix; }
  }

  async function get(chemin) {
    let dernierStatut = 0;
    for (let essai = 0; essai < 3; essai++) {
      const attente = dernier + PAUSE - Date.now();
      if (attente > 0) await dormir(attente);
      dernier = Date.now();
      const r = await fetch(chemin, { credentials: "include" });
      if (r.ok) return await r.text();
      dernierStatut = r.status;
      if (r.status === 429 || r.status >= 500) {
        const ra = parseInt(r.headers.get("Retry-After"), 10);
        await dormir(Math.min(ra > 0 ? ra * 1000 : 20000 * (essai + 1), 45000));
        continue;
      }
      const corps = await r.text();
      if (r.status === 403 && /cloudflare|cf-ray|just a moment/i.test(corps)) {
        throw new ErreurGallica("403 Cloudflare dans le navigateur", "cloudflare",
          "Afficher l'onglet Gallica à l'utilisatrice : si une vérification « humaine » "
          + "s'affiche, c'est à elle de la valider, jamais à Claude. Puis relancer.");
      }
      throw new ErreurGallica("HTTP " + r.status + " sur " + chemin, "http", "Vérifier la requête.");
    }
    if (dernierStatut >= 500) {
      throw new ErreurGallica("Serveur Gallica en erreur (" + dernierStatut + ") sur " + chemin,
        "serveur", "Panne côté Gallica : réessayer plus tard ou reformuler la requête.");
    }
    throw new ErreurGallica("Gallica limite le débit (429 répétés)", "limite_debit",
      "Attendre 2 à 3 minutes, puis espacer les appels et demander moins de résultats.");
  }

  const xml = t => new DOMParser().parseFromString(t, "text/xml");
  const decoder = s => {
    if (!s) return "";
    let t = s;
    for (let i = 0; i < 3; i++) {
      const ta = document.createElement("textarea");
      ta.innerHTML = t;
      const n = ta.value;
      if (n === t) break;
      t = n;
    }
    return t;
  };
  const nettoyer = s => decoder(s)
    .replace(/<span class=['"]highlight['"]>|<\/span>/g, "**")
    .replace(/<[^>]+>/g, " ").replace(/\s+/g, " ").trim();
  const urls = (ark, vue) => {
    const u = { consulter: BASE + "/ark:/12148/" + ark };
    if (vue) {
      u.consulter += "/f" + vue + ".item";
      u.image = BASE + "/iiif/ark:/12148/" + ark + "/f" + vue + "/full/1500,/0/native.jpg";
    }
    return u;
  };

  const CHAMPS = { texte: "gallica", titre: "dc.title", auteur: "dc.creator",
                   sujet: "dc.subject", tout: "gallica" };
  const TYPES = { monographie: "monographie", fascicule: "fascicule",
                  periodique: "publication en série imprimée",
                  manuscrit: "manuscrit", image: "image" };
  const TYPES_CONNUS = ["monographie imprimée", "fascicule", "publication en série imprimée",
                        "manuscrit", "image", "carte"];

  async function sru(requete, { max = 10, debut = 1, collapsing = null } = {}) {
    const p = new URLSearchParams({ operation: "searchRetrieve", version: "1.2",
      query: requete, maximumRecords: String(max), startRecord: String(debut) });
    if (collapsing !== null) p.set("collapsing", collapsing ? "true" : "false");
    const d = xml(await get("/SRU?" + p.toString()));
    const total = parseInt(d.getElementsByTagNameNS("*", "numberOfRecords")[0]?.textContent || "0", 10);
    const resultats = [...d.getElementsByTagNameNS("*", "record")].map(rec => {
      const f = k => [...rec.getElementsByTagNameNS(DC, k)].map(e => nettoyer(e.textContent));
      const ark = (f("identifier").join(" ").match(/ark:\/12148\/([a-z0-9]+)/) || [])[1] || null;
      const r = {
        ark,
        titre: f("title")[0] || "",
        auteur: f("creator").join(", ").replace(/\. Auteur du texte/g, "").slice(0, 200) || null,
        date: f("date")[0] || null,
        type: f("type").find(t => TYPES_CONNUS.includes(t)) || null,
        droits: f("rights").find(x => /domaine|restricted|use/.test(x)) || null,
      };
      if (ark) r.url = urls(ark).consulter;
      else r.lien_externe = f("identifier")[0] || null;   // document d'un partenaire
      return r;
    });
    return { total, resultats };
  }

  const GA = {
    async diagnostic() {
      const t = await get("/SRU?" + new URLSearchParams({ operation: "searchRetrieve",
        version: "1.2", query: 'dc.title all "droit"', maximumRecords: "1" }));
      return { gallica_joignable: /numberOfRecords/.test(t) };
    },

    async cql(requete, opts = {}) {
      const { total, resultats } = await sru(requete, opts);
      return { requete_cql: requete, total, resultats };
    },

    async recherche({ mots, champ = "texte", exact = false, type = null, de = null, a = null,
                      max = 10, page = 1, tri = "pertinence" }) {
      const terme = (exact || mots.includes(" ")) ? '"' + mots + '"' : mots;
      const parts = [CHAMPS[champ] + (exact ? " adj " : " all ") + terme];
      if (type) parts.push('dc.type all "' + TYPES[type] + '"');
      if (de) parts.push('gallicapublication_date>="' + de + '/01/01"');
      if (a) parts.push('gallicapublication_date<="' + a + '/12/31"');
      let q = parts.join(" and ");
      if (tri === "date") q += " sortby dc.date/sort.ascending";
      const { total, resultats } = await sru(q, { max, debut: 1 + (page - 1) * max });
      return { requete_cql: q, total, page, resultats,
        note: "Les entrées sans ark (lien_externe) viennent de bibliothèques partenaires." };
    },

    async periodique(titre) {
      let q = 'dc.title all "' + titre + '" and dc.type all "publication en série imprimée"';
      let { resultats } = await sru(q, { max: 8 });
      if (!resultats.length) ({ resultats } = await sru('dc.title all "' + titre + '"', { max: 8 }));
      const vus = new Set();
      const out = resultats.filter(r => r.ark && r.ark.startsWith("cb") && !vus.has(r.ark) && vus.add(r.ark))
        .map(r => ({ ark_titre: r.ark, titre: r.titre, periode_cataloguee: r.date,
                     url: BASE + "/ark:/12148/" + r.ark + "/date" }));
      return out.length ? { periodiques: out }
        : { error: "Aucun périodique trouvé", fix: "Titre plus court, ou references/periodiques.md." };
    },

    async annees(ark) {
      ark = ark.replace("/date", "");
      const d = xml(await get("/services/Issues?ark=ark:/12148/" + ark + "/date"));
      const annees = [...d.getElementsByTagName("year")].map(e => e.textContent);
      return { ark_titre: ark,
        fascicules_total: parseInt(d.documentElement.getAttribute("totalIssues") || "0", 10) || null,
        premiere_annee: annees[0] || null, derniere_annee: annees[annees.length - 1] || null, annees };
    },

    async fascicules(ark, annee) {
      ark = ark.replace("/date", "");
      const d = xml(await get("/services/Issues?ark=ark:/12148/" + ark + "/date&date=" + annee));
      const fascicules = [...d.getElementsByTagName("issue")].map(e => ({
        ark: e.getAttribute("ark"), date: e.textContent.trim(), url: urls(e.getAttribute("ark")).consulter }));
      return { ark_titre: ark, annee, nb: fascicules.length, fascicules };
    },

    async feuilleter(ark, mots, { de = null, a = null, max = 15 } = {}) {
      ark = ark.replace("/date", "");
      const parts = ['arkPress all "' + ark + '_date"', 'gallica all "' + mots + '"'];
      if (de) parts.push('gallicapublication_date>="' + de + '/01/01"');
      if (a) parts.push('gallicapublication_date<="' + a + '/12/31"');
      const q = parts.join(" and ") + " sortby dc.date/sort.ascending";
      const { total, resultats } = await sru(q, { max, collapsing: false });
      return { ark_titre: ark, expression: mots, fascicules_contenant_l_expression: total,
        fascicules: resultats.filter(r => r.ark).map(r => ({ ark: r.ark, date: r.date, url: r.url })) };
    },

    async chercher(ark, mots, { page = 1 } = {}) {
      let u = "/services/ContentSearch?ark=" + ark + "&query=" + encodeURIComponent(mots);
      if (page > 1) u += "&startResult=" + ((page - 1) * 10 + 1);
      const d = xml(await get(u));
      const extraits = [...d.getElementsByTagName("item")].map(it => {
        const pid = (it.getElementsByTagName("p_id")[0]?.textContent || "").match(/PAG_(\d+)/);
        const vue = pid ? parseInt(pid[1], 10) : null;
        return { vue, extrait: nettoyer(it.getElementsByTagName("content")[0]?.textContent || ""),
                 ...(vue ? urls(ark, vue) : {}) };
      });
      return { ark, expression: mots,
        occurrences_pages: parseInt(d.documentElement.getAttribute("countResults") || "0", 10) || extraits.length,
        page_de_resultats: page, extraits };
    },

    async texte(ark, vue) {
      const m = String(vue).match(/^(\d+)(?:-(\d+))?$/);
      if (!m) return { error: "vue attend un numéro (12) ou un intervalle (12-15)." };
      const v1 = +m[1], v2 = m[2] ? +m[2] : v1;
      if (v2 - v1 + 1 > 20) return { error: "Maximum 20 vues par appel." };
      const pages = [];
      for (let v = v1; v <= v2; v++) {
        const d = xml(await get("/RequestDigitalElement?O=" + ark + "&E=ALTO&Deb=" + v));
        const texte = [...d.getElementsByTagName("TextLine")]
          .map(l => [...l.getElementsByTagName("String")].map(s => s.getAttribute("CONTENT")).join(" "))
          .join("\n");
        pages.push({ vue: v, texte, ...urls(ark, v) });
      }
      return { ark, pages,
        avertissement: "Texte océrisé brut : coquilles possibles, vérifier sur l'image avant toute citation." };
    },

    async pages(ark, vues = null) {
      const d = xml(await get("/services/Pagination?ark=" + ark));
      let corres = [...d.getElementsByTagName("page")].map(p => ({
        vue: parseInt(p.getElementsByTagName("ordre")[0]?.textContent || "0", 10),
        page_imprimee: p.getElementsByTagName("numero")[0]?.textContent || "" }));
      if (vues) corres = corres.filter(c => vues.includes(c.vue));
      return { ark, nb_vues: parseInt(d.getElementsByTagName("nbVueImages")[0]?.textContent || "0", 10) || null,
               correspondance: corres.slice(0, 400) };
    },

    async notice(ark) {
      const d = xml(await get("/services/OAIRecord?ark=" + ark));
      const champs = {};
      for (const k of ["title", "creator", "date", "publisher", "description", "subject",
                       "type", "rights", "source", "relation", "language"]) {
        const v = [...d.getElementsByTagNameNS(DC, k)].map(e => nettoyer(e.textContent));
        if (v.length) champs[k] = v.length > 1 ? v : v[0];
      }
      champs.url = urls(ark).consulter;
      return champs;
    },
  };

  // Toute erreur devient un JSON {error, cause, fix}, comme dans le script Python.
  for (const nom of Object.keys(GA)) {
    const fn = GA[nom];
    GA[nom] = async (...args) => {
      try { return await fn.apply(GA, args); }
      catch (e) { return { error: e.message, cause: e.cause || "inconnue", fix: e.fix || "Relancer l'appel." }; }
    };
  }
  window.GA = GA;
  return "Module Gallica installé : utiliser await GA.diagnostic(), GA.recherche({...}), etc.";
})();
