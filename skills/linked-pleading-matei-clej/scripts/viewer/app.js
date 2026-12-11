/* Linked Pleading viewer — proposition-linked, faithful PDF bundle(s).
 *
 * Left pane shows the pleading (propositions are clickable spans).  The Record
 * pane renders the ACTUAL source bundle via PDF.js (pixel-faithful).  An
 * optional Authorities pane renders a second bundle the same way; anchors with
 * bundle=auth jump and highlight there, in a distinct colour, so a factual
 * pin and a legal-principle pin can never be confused.  Selecting a
 * proposition jumps to the source page and draws a faint paragraph box plus a
 * bright highlight over the exact words — placed from normalised bboxes, so
 * the overlay matches the rendered page at any zoom.
 */
(function () {
  "use strict";

  const $ = (id) => document.getElementById(id);
  const state = { data: null, prop: 0, anchor: 0 };

  // ---- panes --------------------------------------------------------------- //
  function makePane(prefix) {
    const isAuth = prefix === "auth";
    return {
      prefix, pdf: null, page: 1, pageCount: 1, scale: 1, fit: true, token: 0,
      section: $(isAuth ? "auth" : "right"),
      divider: $(isAuth ? "divider2" : "divider"),
      toggleBtn: $(isAuth ? "auth-toggle" : "record-toggle"),
      scroll: $(prefix + "-scroll"), stage: $(prefix + "-stage"),
      canvas: $(prefix + "-canvas"), overlay: $(prefix + "-overlay"),
      counter: $(prefix + "-counter"),
    };
  }
  const panes = { main: null, auth: null };

  function paneFor(a) { return a && a.bundle === "auth" ? panes.auth : panes.main; }
  function paneVisible(p) { return p && p.pdf && !p.section.classList.contains("hidden"); }

  // Show/hide ANY PDF pane.  A hidden pane still remembers its target page (set
  // by gotoAnchor), so toggling it back on lands on the right page with the
  // current highlight.  Stepping never force-opens a pane you closed — that is
  // what makes the one-pane "just read the summary" view stable.
  function setPaneVisible(pane, show) {
    if (!pane || !pane.pdf) return;
    pane.section.classList.toggle("hidden", !show);
    pane.divider.classList.toggle("hidden", !show);
    pane.toggleBtn.classList.toggle("off", !show);
    refitVisible();
  }

  function refitVisible() {
    [panes.main, panes.auth].forEach((p) => {
      if (paneVisible(p) && p.fit) renderPanePage(p, p.page).then(() => redraw(p));
    });
  }

  // ---- bootstrap ---------------------------------------------------------- //
  async function init() {
    if (LP.ready) await LP.ready;          // self-contained build: library loads async
    const pdfjsLib = globalThis.pdfjsLib;
    if (!pdfjsLib) throw new Error("PDF.js did not load.");
    pdfjsLib.GlobalWorkerOptions.workerSrc = LP.pdfWorkerSrc;
    // Self-contained build: a worker started from the embedded copy, when the
    // browser allows one; otherwise PDF.js reads the PDF on the page's own thread.
    const port = LP.pdfWorker ? await LP.pdfWorker() : null;
    if (port) pdfjsLib.GlobalWorkerOptions.workerPort = port;
    const PDF_OPTS = LP.pdfOptions || {};
    state.data = await LP.getData();
    $("doc-title").textContent = state.data.title || "Linked Pleading";
    renderReport();
    renderLeft();

    panes.main = makePane("pdf");
    panes.auth = makePane("auth");

    const src = await LP.getPdf();
    panes.main.pdf = await pdfjsLib.getDocument(
      typeof src === "string" ? { url: src, ...PDF_OPTS } : { data: src, ...PDF_OPTS }).promise;
    panes.main.pageCount = panes.main.pdf.numPages;

    const asrc = LP.getAuthPdf ? await LP.getAuthPdf() : null;
    if (asrc) {
      panes.auth.pdf = await pdfjsLib.getDocument(
        typeof asrc === "string" ? { url: asrc, ...PDF_OPTS } : { data: asrc, ...PDF_OPTS }).promise;
      panes.auth.pageCount = panes.auth.pdf.numPages;
      $("auth-toggle").classList.remove("hidden");
      setPaneVisible(panes.auth, true);
      await renderPanePage(panes.auth, 1);
    }

    wireControls();
    if (state.data.propositions.length) selectProp(0, 0);
    else { await renderPanePage(panes.main, 1); }
  }

  // ---- left pane ---------------------------------------------------------- //
  function renderLeft() {
    const el = $("pleading");
    el.innerHTML = state.data.html || "<p><em>(empty pleading)</em></p>";
    el.querySelectorAll(".prop").forEach((node) => {
      node.addEventListener("click", () => selectProp(+node.dataset.i, 0));
    });
    el.querySelectorAll("sup.cite").forEach((node) => {
      node.addEventListener("click", (e) => { e.stopPropagation(); selectProp(+node.dataset.i, +(node.dataset.k || 0)); });
    });
  }

  function renderReport() {
    const c = (state.data.report && state.data.report.counts) || {};
    $("report").innerHTML =
      `anchors: <b class="ok">${c.located || 0} located</b> · ` +
      `<b class="approx">${c.approx || 0} approx</b> · ` +
      `<b class="bad">${c.unlocated || 0} unlocated</b>` +
      (c.ambiguous ? ` · <b class="approx">${c.ambiguous} ambiguous</b>` : "");
  }

  // ---- selection ---------------------------------------------------------- //
  function selectProp(i, anchorIdx) {
    const props = state.data.propositions;
    if (!props.length) return;
    state.prop = Math.max(0, Math.min(i, props.length - 1));
    state.anchor = anchorIdx || 0;
    $("prop-counter").textContent = `${state.prop + 1} / ${props.length}`;

    document.querySelectorAll(".prop.active").forEach((n) => n.classList.remove("active"));
    const node = $(`prop-${state.prop}`);
    if (node) {
      node.classList.add("active");
      node.scrollIntoView({ behavior: "smooth", block: "center" });
    }
    // new proposition: stale highlights from the previous one go
    clearOverlay(panes.main);
    if (panes.auth.pdf) clearOverlay(panes.auth);
    renderChips();
    updateAnchorBar();
    gotoAnchor();
  }

  // Step to anchor k of the current proposition (wraps both ways).
  function setAnchor(k) {
    const anchors = state.data.propositions[state.prop].anchors;
    if (!anchors.length) return;
    state.anchor = ((k % anchors.length) + anchors.length) % anchors.length;
    renderChips();
    updateAnchorBar();
    gotoAnchor();
  }

  // Prev/Next walk EVERY pin: drain the current proposition's anchors first
  // (the proportional bar fills chunk by chunk), then move to the next
  // proposition.  Stepping back lands on the previous proposition's LAST
  // anchor, so the walk is symmetric.
  function stepForward() {
    const props = state.data.propositions;
    if (!props.length) return;
    if (state.anchor < props[state.prop].anchors.length - 1) setAnchor(state.anchor + 1);
    else if (state.prop < props.length - 1) selectProp(state.prop + 1, 0);
  }
  function stepBack() {
    const props = state.data.propositions;
    if (!props.length) return;
    if (state.anchor > 0) setAnchor(state.anchor - 1);
    else if (state.prop > 0) selectProp(state.prop - 1, props[state.prop - 1].anchors.length - 1);
  }

  function renderChips() {
    const wrap = $("anchor-chips");
    wrap.innerHTML = "";
    const anchors = state.data.propositions[state.prop].anchors;
    anchors.forEach((a, k) => wrap.appendChild(chip(a, k)));
  }

  function chip(a, k) {
    const el = document.createElement("span");
    el.className = "chip" + (k === state.anchor ? " active" : "") +
      (a.bundle === "auth" ? " auth" : "");
    const color = a.status === "located" ? "var(--ok)" : a.status === "approx" ? "var(--approx)" : "var(--bad)";
    const label = (a.bundle === "auth" ? "⚖ " : "") + (a.loc || a.src || `src ${k + 1}`);
    const spans = pageSpansOf(a);
    let pageTxt = "";
    if (spans.length === 1) pageTxt = ` · p.${spans[0].page}`;
    else if (spans.length > 1) {
      const nums = spans.map((p) => p.page);
      pageTxt = ` · pp.${Math.min(...nums)}–${Math.max(...nums)}`;  // spans a page break
    }
    const amb = (a.occurrences || 0) > 1 ? ` ·×${a.occurrences}` : "";
    el.innerHTML = `<span class="dot" style="background:${color}"></span>${escapeHtml(label)}` +
      pageTxt + (a.status !== "located" ? ` (${a.status})` : "") + amb;
    el.title = (amb ? `quote matches ${a.occurrences} places — add page= to disambiguate\n` : "")
      + (a.quote || "");
    el.addEventListener("click", () => setAnchor(k));
    return el;
  }

  // ---- proportional anchor bar (left pane) -------------------------------- //
  // When a proposition rests on more than one passage, a small bar pops up
  // under it, aligned to the start of the line; stepping through the
  // contributing passages fills it proportionally (anchor 2 of 5 -> 40%).
  function updateAnchorBar() {
    let bar = document.getElementById("anchor-bar");
    const props = state.data.propositions;
    const anchors = props.length ? props[state.prop].anchors : [];
    const node = $(`prop-${state.prop}`);
    if (!node || anchors.length < 2) { if (bar) bar.remove(); return; }

    if (bar && +bar.dataset.prop !== state.prop) { bar.remove(); bar = null; }
    if (!bar) {
      bar = document.createElement("div");
      bar.id = "anchor-bar";
      bar.className = "anchor-bar";
      bar.dataset.prop = state.prop;
      for (let i = 1; i < anchors.length; i++) {   // segment ticks
        const t = document.createElement("span");
        t.className = "tick";
        t.style.left = (i / anchors.length * 100) + "%";
        bar.appendChild(t);
      }
      const fill = document.createElement("div");
      fill.className = "fill";
      bar.appendChild(fill);
      $("pleading").appendChild(bar);
    }

    // Position: under the passage's last line, at the beginning of the line.
    const rects = node.getClientRects();
    if (!rects.length) { bar.remove(); return; }
    const last = rects[rects.length - 1];
    const host = $("pleading").getBoundingClientRect();
    const para = node.closest("p");
    const lineStart = (para ? para.getBoundingClientRect() : host).left;
    bar.style.left = (lineStart - host.left) + "px";
    bar.style.top = (last.bottom - host.top + 2) + "px";

    // the fill takes the colour of the pane the active anchor points at
    const fill = bar.querySelector(".fill");
    fill.classList.toggle("auth", anchors[state.anchor].bundle === "auth");
    // rAF so a freshly created bar animates its fill in from 0.
    requestAnimationFrame(() => {
      fill.style.width = ((state.anchor + 1) / anchors.length * 100) + "%";
    });
  }

  // A match may span pages.  Normalise any anchor to a list of per-page spans;
  // older pleading.json without pageSpans falls back to its single-page fields.
  function pageSpansOf(a) {
    if (a && a.pageSpans && a.pageSpans.length) return a.pageSpans;
    if (a && a.page && a.spanBboxes && a.spanBboxes.length) {
      return [{ page: a.page, spanBboxes: a.spanBboxes, blockBbox: a.blockBbox }];
    }
    return [];
  }

  async function gotoAnchor() {
    const a = state.data.propositions[state.prop].anchors[state.anchor];
    const spans = pageSpansOf(a);
    if (!spans.length) return;    // unlocated — nothing to highlight; leave pages as-is
    const pane = paneFor(a);
    if (!pane.pdf) return;        // anchor's bundle not loaded
    pane.page = spans[0].page;    // remember the target page even while hidden
    if (!paneVisible(pane)) return;  // a pane you closed stays closed; it is
                                     // pre-positioned and draws when toggled on
    await renderPanePage(pane, spans[0].page);
    drawHighlights(pane, a);
  }

  // ---- pdf rendering ------------------------------------------------------ //
  function visiblePdfPanes() {
    return [panes.main, panes.auth].filter(
      (p) => p && p.pdf && !p.section.classList.contains("hidden"));
  }

  // Fit mode uses ONE shared available width across the visible PDF panes (the
  // narrowest), so a page of given dimensions renders at the SAME scale in the
  // record pane and the authorities pane — the evidence pages are the same size
  // as the authorities pages, never bigger just because their pane is wider.
  // Each page is still fit to its own width, so a wider page never shrinks the
  // rest of the bundle; only the pane-to-pane scale is harmonised.
  function sharedFitAvail(pane) {
    const vis = visiblePdfPanes();
    const widths = vis.map((p) => p.scroll.clientWidth - 36); // 18px padding each side
    const w = widths.length ? Math.min(...widths) : (pane.scroll.clientWidth - 36);
    return Math.max(80, w);
  }

  function fitScale(pane, page) {
    const avail = sharedFitAvail(pane);
    const vp1 = page.getViewport({ scale: 1 });
    return Math.max(0.2, avail / vp1.width);
  }

  async function renderPanePage(pane, n) {
    if (!pane.pdf) return;
    const my = ++pane.token;
    n = Math.max(1, Math.min(n, pane.pageCount));
    pane.page = n;
    const page = await pane.pdf.getPage(n);
    if (my !== pane.token) return;
    const scale = pane.fit ? fitScale(pane, page) : pane.scale;
    pane.scale = scale;
    const vp = page.getViewport({ scale });
    const canvas = pane.canvas;
    const ctx = canvas.getContext("2d");
    const dpr = window.devicePixelRatio || 1;
    canvas.width = Math.floor(vp.width * dpr);
    canvas.height = Math.floor(vp.height * dpr);
    canvas.style.width = vp.width + "px";
    canvas.style.height = vp.height + "px";
    pane.stage.style.width = vp.width + "px";
    pane.stage.style.height = vp.height + "px";
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    await page.render({ canvasContext: ctx, viewport: vp }).promise;
    if (my !== pane.token) return;
    pane.counter.textContent = `page ${n} / ${pane.pageCount}`;
    clearOverlay(pane);
  }

  function clearOverlay(pane) { if (pane && pane.overlay) pane.overlay.innerHTML = ""; }

  function drawHighlights(pane, a) {
    const W = parseFloat(pane.stage.style.width), H = parseFloat(pane.stage.style.height);
    const overlay = pane.overlay;
    overlay.innerHTML = "";
    // Draw only the portion of the match that lives on the CURRENTLY rendered
    // page — a cross-page match never lands page-2 rects on page-1 coordinates.
    const ps = pageSpansOf(a).find((p) => p.page === pane.page);
    if (!ps) return;
    // Authority pins draw in their own colour family so a legal-principle link
    // can never be mistaken for a factual-record link.
    const authCls = a.bundle === "auth" ? " auth" : "";
    if (ps.blockBbox) overlay.appendChild(rect(ps.blockBbox, W, H, "hl-block" + authCls));
    // An `approx` (fuzzy) match is NOT a verified verbatim pin — render it in a
    // visually distinct style so a near-miss never reads as a confirmed quote.
    const spanCls = (a.status === "approx" ? "hl-span approx" : "hl-span") + authCls;
    let first = null;
    ps.spanBboxes.forEach((b) => {
      const r = rect(b, W, H, spanCls);
      overlay.appendChild(r);
      if (!first) first = r;
    });
    if (first) {
      // bring the highlight into view inside the scroller, then flash it
      const scroll = pane.scroll;
      const target = first.offsetTop - scroll.clientHeight / 2 + first.offsetHeight / 2;
      scroll.scrollTo({ top: Math.max(0, pane.stage.offsetTop + target), behavior: "smooth" });
      first.classList.add("flash");
      setTimeout(() => first && first.classList.remove("flash"), 1200);
    }
  }

  function rect(b, W, H, cls) {
    const d = document.createElement("div");
    d.className = cls;
    d.style.left = (b[0] * W) + "px";
    d.style.top = (b[1] * H) + "px";
    d.style.width = ((b[2] - b[0]) * W) + "px";
    d.style.height = ((b[3] - b[1]) * H) + "px";
    return d;
  }

  // ---- controls ----------------------------------------------------------- //
  function wireControls() {
    $("prev").onclick = stepBack;
    $("next").onclick = stepForward;
    $("record-toggle").onclick = () => setPaneVisible(panes.main, !paneVisible(panes.main));
    $("auth-toggle").onclick = () => setPaneVisible(panes.auth, !paneVisible(panes.auth));

    const wirePane = (pane, prev, next, zin, zout, fit) => {
      $(prev).onclick = async () => { await renderPanePage(pane, pane.page - 1); redraw(pane); };
      $(next).onclick = async () => { await renderPanePage(pane, pane.page + 1); redraw(pane); };
      $(zin).onclick = async () => { pane.fit = false; pane.scale *= 1.2; await renderPanePage(pane, pane.page); redraw(pane); };
      $(zout).onclick = async () => { pane.fit = false; pane.scale /= 1.2; await renderPanePage(pane, pane.page); redraw(pane); };
      $(fit).onclick = async () => { pane.fit = true; await renderPanePage(pane, pane.page); redraw(pane); };
    };
    wirePane(panes.main, "page-prev", "page-next", "zoom-in", "zoom-out", "fit");
    wirePane(panes.auth, "auth-page-prev", "auth-page-next", "auth-zoom-in", "auth-zoom-out", "auth-fit");

    document.addEventListener("keydown", (e) => {
      if (e.target.tagName === "INPUT" || e.target.tagName === "TEXTAREA") return;
      if (e.key === "ArrowLeft") { stepBack(); e.preventDefault(); }
      else if (e.key === "ArrowRight") { stepForward(); e.preventDefault(); }
      else if (e.key === "ArrowUp") { renderPanePage(panes.main, panes.main.page - 1).then(() => redraw(panes.main)); e.preventDefault(); }
      else if (e.key === "ArrowDown") { renderPanePage(panes.main, panes.main.page + 1).then(() => redraw(panes.main)); e.preventDefault(); }
      else if (e.key === "Tab") {
        // Tab cycles the passages contributing to this proposition, wrapping.
        const p = state.data.propositions[state.prop];
        if (p && p.anchors.length > 1) {
          setAnchor(state.anchor + (e.shiftKey ? -1 : 1));
          e.preventDefault();
        }
      }
    });

    let resizeT;
    window.addEventListener("resize", () => {
      clearTimeout(resizeT);
      resizeT = setTimeout(() => {
        updateAnchorBar();   // reflow moved the proposition's lines
        refitVisible();
      }, 150);
    });
  }

  function redraw(pane) {
    const a = state.data.propositions[state.prop] &&
      state.data.propositions[state.prop].anchors[state.anchor];
    if (a && paneFor(a) === pane && pageSpansOf(a).some((p) => p.page === pane.page)) {
      drawHighlights(pane, a);
    }
  }

  function escapeHtml(s) {
    return String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  }

  init().catch((err) => {
    document.body.replaceChildren();
    const pre = document.createElement("pre");
    pre.style.cssText = "padding:24px;color:#b22222";
    pre.textContent = "Viewer error:\n" + (err && err.stack || err);
    document.body.appendChild(pre);
  });
})();
