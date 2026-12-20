/* Gereksinim Gorusmecisi — Canli Streaming Sohbet, 6 Kategorili Liste, Teyit + Arka Plan Rapor UI */

const CATEGORIES = [
  { key: "aktorler", label: "Aktörler (Roller)" },
  { key: "is_akislari", label: "İş Akışları" },
  { key: "veriler", label: "Veriler ve Kayıtlar" },
  { key: "is_kurallari", label: "İş Kuralları & Limitler" },
  { key: "entegrasyonlar", label: "Entegrasyonlar" },
  { key: "fonksiyonel_olmayan", label: "Hız, Güvenlik & Erişim" },
];

const state = {
  sessions: [],
  active: null, // full serialized session record
  view: "chat",
  streaming: false,
  pollTimer: null,
  reportStartTs: null,
  summaryItems: [],
  summaryStreamingSid: null,
  summaryPromise: null,
};

// Musteri ozeti bolumleri (sunucudaki SUMMARY_SECTIONS ile ayni sira)
const SUMMARY_SECTIONS = [
  ["aktorler", "Sistemde yer alacak kişiler"],
  ["is_akislari", "Neler yapılabilecek"],
  ["veriler", "Sistemde tutulacak bilgiler"],
  ["is_kurallari", "Sistemin uyacağı kurallar"],
  ["entegrasyonlar", "Bağlantılar ve bildirimler"],
  ["fonksiyonel_olmayan", "Nasıl çalışacak"],
];
const SUMMARY_INTRO = "Anlattıklarınıza göre işletmeniz için hazırlayacağımız sistem şöyle olacak:";

const $ = (id) => document.getElementById(id);

function escapeHtml(s) {
  return String(s ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

async function api(url, opts = {}) {
  const res = await fetch(url, {
    headers: { "Content-Type": "application/json", ...(opts.headers || {}) },
    ...opts,
  });
  if (!res.ok) {
    let msg = `HTTP ${res.status}`;
    try {
      const d = await res.json();
      msg = d.detail || msg;
    } catch {}
    throw new Error(msg);
  }
  return res.json();
}

/* ---------- Health & Sessions ---------- */
async function checkHealth() {
  // Her sey yolundaysa sol alt kose bos kalir; yalnizca bir sorun oldugunda uyari gosterilir.
  let problem = null;
  try {
    const h = await api("/api/health");
    if (!h.ollama_alive) problem = "Ollama kapalı (ollama serve)";
    else if (!h.model_ready) problem = `Model eksik: ${h.default_model}`;
  } catch {
    problem = "Sunucuya ulaşılamadı";
  }
  $("sidebarFooter").classList.toggle("hidden", !problem);
  if (problem) $("ollamaStatus").innerHTML = `<span class="dot"></span><span>${escapeHtml(problem)}</span>`;
}

async function refreshSessions() {
  const d = await api("/api/sessions");
  state.sessions = d.sessions || [];
  renderSessionList();
}

function renderSessionList() {
  const box = $("sessionList");
  if (!state.sessions.length) {
    box.innerHTML = `<div class="muted" style="padding:8px 6px;color:#94a3b8;">Henüz kayıtlı görüşme yok.</div>`;
    return;
  }
  box.innerHTML = state.sessions
    .map((s) => {
      const isActive = state.active && state.active.session_id === s.session_id;
      const pct = Math.round((s.completion_ratio || 0) * 100);
      const rBadge = s.report_status === "done" ? "Rapor ✓" : s.report_status === "running" ? "Analiz..." : `%${pct}`;
      return `
        <div class="session-item ${isActive ? "active" : ""}" data-sid="${escapeHtml(s.session_id)}">
          <div class="session-item-title">${escapeHtml(s.proje_adi)}</div>
          <div class="session-item-meta">
            <span>${escapeHtml(s.sektor.slice(0, 22))}</span>
            <span>${rBadge}</span>
          </div>
          <button class="session-del-btn" data-del="${escapeHtml(s.session_id)}" title="Sil">✕</button>
        </div>
      `;
    })
    .join("");

  box.querySelectorAll(".session-item").forEach((el) => {
    el.addEventListener("click", (e) => {
      if (e.target.dataset.del) return;
      loadSession(el.dataset.sid);
    });
  });
  box.querySelectorAll(".session-del-btn").forEach((btn) => {
    btn.addEventListener("click", async (e) => {
      e.stopPropagation();
      const sid = btn.dataset.del;
      if (!confirm("Bu görüşme kaydını silmek istiyor musunuz?")) return;
      await api(`/api/sessions/${sid}`, { method: "DELETE" });
      if (state.active && state.active.session_id === sid) {
        state.active = null;
        stopPolling();
        showEmptyState();
      }
      await refreshSessions();
    });
  });
}

async function loadSession(sid, initialView = null) {
  stopPolling();
  state.reportStartTs = null;
  const rec = await api(`/api/sessions/${sid}`);
  state.active = rec;
  $("emptyState").classList.add("hidden");
  $("viewTabs").classList.remove("hidden");
  $("activeProjectTitle").textContent = rec.proje_adi;
  const badge = $("activeSectorBadge");
  badge.textContent = rec.sektor;
  badge.classList.remove("hidden");
  $("customerThankYou").classList.add("hidden");

  // Teyit formu varsayilanlari
  const conf = rec.confirmation || {};
  $("confName").value = conf.musteri_adi || "";
  $("confPriority").value = conf.oncelik || "Normal";
  $("confNote").value = conf.ek_not || "";
  const validModes = ["verified_fast", "verified_deep", "quick"];
  $("reportModeSelect").value = validModes.includes(rec.report_mode) ? rec.report_mode : "verified_fast";

  renderChatMessages();
  renderChecklistPanel();
  updateBgBanner();
  renderReportState();
  renderSessionList();

  const targetView = initialView || (rec.report_status === "done" ? "report" : "chat");
  switchView(targetView);

  if (rec.report_status === "running") {
    startReportPolling();
  }
}

function showEmptyState() {
  $("emptyState").classList.remove("hidden");
  $("viewTabs").classList.add("hidden");
  $("viewChat").classList.add("hidden");
  $("viewConfirm").classList.add("hidden");
  $("viewReport").classList.add("hidden");
  $("activeProjectTitle").textContent = "Hoş Geldiniz";
  $("activeSectorBadge").classList.add("hidden");
}

function switchView(view) {
  state.view = view;
  document.querySelectorAll(".tab-btn").forEach((b) => {
    b.classList.toggle("active", b.dataset.view === view);
  });
  $("viewChat").classList.toggle("hidden", view !== "chat");
  $("viewConfirm").classList.toggle("hidden", view !== "confirm");
  $("viewReport").classList.toggle("hidden", view !== "report");

  if (view === "confirm" && state.active) {
    renderConfirmGrid();
    const sid = state.active.session_id;
    if (state.active.report_status === "running") startReportPolling();
    // Model ayni anda tek is yapar: once musterinin okuyacagi sade ozet akar, ardindan teknik rapor
    // arka planda baslar (musteri ozeti okurken rapor hazirlanir).
    ensureCustomerSummary(false).finally(() => {
      if (!state.active || state.active.session_id !== sid) return;
      if (state.active.report_status === "idle" || state.active.report_status === "error") {
        triggerBackgroundReport(false);
      }
    });
    updateBgBanner();
  }
  if (view === "report" && state.active) {
    if (state.active.report_status === "idle" || (state.active.report_status === "done" && state.active.report_stale)) {
      triggerBackgroundReport(Boolean(state.active.report_stale));
    }
    renderReportState();
  }
}

/* ---------- Chat & SSE Streaming ---------- */
function renderChatMessages() {
  const box = $("chatMessages");
  const turns = (state.active && state.active.turlar) || [];
  box.innerHTML = turns
    .map(
      (t) => `
      <div class="msg-row ${t.rol}">
        <div class="msg-sender">${t.rol === "bot" ? "İş Analisti Botu" : "Müşteri"} · Tur ${t.no}</div>
        <div class="msg-bubble">${escapeHtml(t.metin)}</div>
      </div>`
    )
    .join("");
  box.scrollTop = box.scrollHeight;
}

function appendTempBubble(rol, text, turnLabel) {
  const box = $("chatMessages");
  const row = document.createElement("div");
  row.className = `msg-row ${rol}`;
  row.innerHTML = `
    <div class="msg-sender">${rol === "bot" ? "İş Analisti Botu" : "Müşteri"} · ${turnLabel}</div>
    <div class="msg-bubble"></div>
  `;
  const bubble = row.querySelector(".msg-bubble");
  bubble.textContent = text;
  box.appendChild(row);
  box.scrollTop = box.scrollHeight;
  return bubble;
}

async function sendChatMessage(text) {
  if (!state.active || state.streaming || !text.trim()) return;
  state.streaming = true;
  $("btnSend").disabled = true;
  $("chatInput").value = "";

  const sid = state.active.session_id;
  const trimmed = text.trim();
  const userBubble = appendTempBubble("musteri", trimmed, "Gönderiliyor...");
  const userRow = userBubble.closest(".msg-row");
  const userSender = userRow ? userRow.querySelector(".msg-sender") : null;
  const botBubble = appendTempBubble("bot", "Yanıt yazılıyor...", "Canlı");
  let startedTokens = false;
  let acceptedByServer = false;

  try {
    const res = await fetch(`/api/sessions/${sid}/message/stream`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ metin: trimmed }),
    });
    if (!res.ok) {
      const err = await res.json().catch(() => ({}));
      throw new Error(err.detail || `HTTP ${res.status}`);
    }

    const reader = res.body.getReader();
    const decoder = new TextDecoder("utf-8");
    let buf = "";

    while (true) {
      const { value, done } = await reader.read();
      if (done) break;
      buf += decoder.decode(value, { stream: true });
      const parts = buf.split("\n\n");
      buf = parts.pop() || "";

      for (const block of parts) {
        let evName = "message";
        let dataLine = "";
        for (const ln of block.split("\n")) {
          if (ln.startsWith("event:")) evName = ln.slice(6).trim();
          else if (ln.startsWith("data:")) dataLine += ln.slice(5).trim();
        }
        if (!dataLine) continue;
        const payload = JSON.parse(dataLine);

        if (evName === "user_turn") {
          acceptedByServer = true;
          state.active.turlar.push(payload);
          if (userSender) userSender.textContent = `Müşteri · Tur ${payload.no}`;
        } else if (evName === "token") {
          if (!startedTokens) {
            botBubble.textContent = "";
            startedTokens = true;
          }
          botBubble.textContent += payload.text;
          $("chatMessages").scrollTop = $("chatMessages").scrollHeight;
        } else if (evName === "bot_turn") {
          state.active.turlar.push(payload.turn);
          state.active.tamamlandi = payload.tamamlandi;
          // Akis bitince sunucunun onardigi (Turkce cekim duzeltmeli) kayitli metni goster
          botBubble.textContent = payload.turn.metin;
        } else if (evName === "checklist_updating") {
          $("checklistUpdating").classList.remove("hidden");
        } else if (evName === "checklist") {
          $("checklistUpdating").classList.add("hidden");
          state.active.kontrol_listesi = payload.kontrol_listesi;
          state.active.checklist_audit = payload.checklist_audit || null;
          state.active.completion_ratio = payload.completion_ratio;
          state.active.filled_categories = payload.filled_categories;
          state.active.tamamlandi = payload.tamamlandi;
          renderChecklistPanel();
          refreshSessions();
        } else if (evName === "error") {
          botBubble.textContent = `Hata: ${payload.message}`;
        }
      }
    }
  } catch (err) {
    botBubble.textContent = `Bağlantı hatası: ${err.message}`;
    if (!acceptedByServer) {
      if (userSender) userSender.textContent = "Müşteri · Gönderilemedi (Kaydedilmedi)";
      if (userRow) userRow.classList.add("failed");
      if (!$("chatInput").value) $("chatInput").value = trimmed;
    }
  } finally {
    $("checklistUpdating").classList.add("hidden");
    state.streaming = false;
    $("btnSend").disabled = false;
    $("chatInput").focus();
  }
}

/* ---------- Right Panel & Confirmation Checklist ---------- */
function buildChecklistCardHtml(cat, items, editable = true, auditItems = null) {
  const listHtml = items.length
    ? `<ul class="cat-items">${items
        .map((it, idx) => {
          const aud = auditItems && auditItems[idx];
          const ungrounded = aud && aud.grounded === false;
          const warnHtml = ungrounded
            ? `<span class="ungrounded-badge" title="Bu madde müşteri sözlerinde doğrudan eşleşmedi; lütfen doğruluğunu kontrol edin veya düzenleyin.">⚠ Teyit</span>`
            : "";
          return `
          <li class="cat-item ${ungrounded ? "cat-item-warn" : ""}">
            <span class="cat-item-text">${escapeHtml(it)} ${warnHtml}</span>
            ${editable ? `<button data-cat="${cat.key}" data-idx="${idx}" title="Kaldır">✕</button>` : ""}
          </li>`;
        })
        .join("")}</ul>`
    : `<div class="cat-empty">Henüz bilgi toplanmadı</div>`;

  const addHtml = editable
    ? `<div class="cat-add-row">
         <input type="text" data-add-input="${cat.key}" placeholder="Madde ekle..." />
         <button type="button" data-add-btn="${cat.key}">+ Ekle</button>
       </div>`
    : "";

  return `
    <div class="cat-card">
      <div class="cat-card-head">
        <span class="cat-title">${escapeHtml(cat.label)}</span>
        <span class="cat-count ${items.length ? "filled" : ""}">${items.length}</span>
      </div>
      ${listHtml}
      ${addHtml}
    </div>
  `;
}

function bindChecklistEvents(container) {
  container.querySelectorAll("button[data-cat][data-idx]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const cat = btn.dataset.cat;
      const idx = Number(btn.dataset.idx);
      state.active.kontrol_listesi[cat].splice(idx, 1);
      await saveManualChecklist();
    });
  });

  container.querySelectorAll("button[data-add-btn]").forEach((btn) => {
    const cat = btn.dataset.addBtn;
    const inp = container.querySelector(`input[data-add-input="${cat}"]`);
    const doAdd = async () => {
      const val = (inp.value || "").trim();
      if (!val) return;
      state.active.kontrol_listesi[cat].push(val);
      inp.value = "";
      await saveManualChecklist();
    };
    btn.addEventListener("click", doAdd);
    inp.addEventListener("keydown", (e) => {
      if (e.key === "Enter") {
        e.preventDefault();
        doAdd();
      }
    });
  });
}

async function saveManualChecklist() {
  const sid = state.active.session_id;
  const res = await api(`/api/sessions/${sid}/checklist`, {
    method: "PUT",
    body: JSON.stringify(state.active.kontrol_listesi),
  });
  state.active.kontrol_listesi = res.kontrol_listesi;
  state.active.checklist_audit = res.checklist_audit || null;
  state.active.completion_ratio = res.completion_ratio;
  state.active.filled_categories = res.filled_categories;
  state.active.report_stale = Boolean(res.report_stale);
  state.active.summary_stale = Boolean(res.summary_stale);
  renderChecklistPanel();
  if (state.view === "confirm") renderConfirmGrid();
  updateSummaryStaleBar();
  updateBgBanner();
  renderReportState();
}

function renderChecklistPanel() {
  if (!state.active) return;
  const kl = state.active.kontrol_listesi;
  const aud = state.active.checklist_audit || {};
  const pct = Math.round((state.active.completion_ratio || 0) * 100);
  $("checklistProgress").style.width = `${pct}%`;
  $("checklistMeta").textContent = `${state.active.filled_categories || 0} / 6 kategori dolu (%${pct})`;

  const box = $("checklistCards");
  box.innerHTML = CATEGORIES.map((c) => buildChecklistCardHtml(c, kl[c.key] || [], true, aud[c.key])).join("");
  bindChecklistEvents(box);
}

function renderConfirmGrid() {
  if (!state.active) return;
  const kl = state.active.kontrol_listesi;
  const aud = state.active.checklist_audit || {};
  const box = $("confirmChecklistGrid");
  box.innerHTML = CATEGORIES.map((c) => buildChecklistCardHtml(c, kl[c.key] || [], true, aud[c.key])).join("");
  bindChecklistEvents(box);
}

/* ---------- Musteri Ozeti (sade dil) ---------- */
async function readSSE(res, onEvent) {
  const reader = res.body.getReader();
  const decoder = new TextDecoder("utf-8");
  let buf = "";
  while (true) {
    const { value, done } = await reader.read();
    if (done) break;
    buf += decoder.decode(value, { stream: true });
    const parts = buf.split("\n\n");
    buf = parts.pop() || "";
    for (const block of parts) {
      let evName = "message";
      let dataLine = "";
      for (const ln of block.split("\n")) {
        if (ln.startsWith("event:")) evName = ln.slice(6).trim();
        else if (ln.startsWith("data:")) dataLine += ln.slice(5).trim();
      }
      if (dataLine) onEvent(evName, JSON.parse(dataLine));
    }
  }
}

function setSummaryStatus(kind, text) {
  const el = $("summaryStatus");
  el.className = kind === "error" ? "summary-status err" : "summary-status";
  el.innerHTML = kind === "running"
    ? `<span class="spinner-sm"></span><span>${escapeHtml(text)}</span>`
    : `<span>${escapeHtml(text || "")}</span>`;
}

function renderSummaryItems(items, finished = false) {
  // Tum maddeler tek bir butun olarak kendi bolumlerinde gosterilir; teyit sorusu en sonda, hepsi icin sorulur.
  const html = SUMMARY_SECTIONS.map(([cat, title]) => {
    const ms = items.filter((m) => m.kategori === cat);
    if (!ms.length) return "";
    const body = cat === "aktorler"
      ? `<div class="summary-chips">${ms.map((m) => `<span class="summary-chip">${escapeHtml(m.metin)}</span>`).join("")}</div>`
      : `<ul>${ms.map((m) => `<li>${escapeHtml(m.metin)}</li>`).join("")}</ul>`;
    return `<div class="summary-section"><h4>${escapeHtml(title)}</h4>${body}</div>`;
  }).join("");
  $("summarySections").innerHTML = html || (finished
    ? `<p class="muted">Görüşmeden henüz özetlenecek bir bilgi çıkmadı.</p>`
    : "");
  const ask = finished && items.length > 0;
  $("summaryAskBox").classList.toggle("hidden", !ask);
  if (ask) {
    const inferred = items.some((m) => m.teyit);
    $("summaryAskText").textContent =
      (inferred ? "Bazı ayrıntıları konuşmanın akışından biz tamamladık; lütfen hepsine bir göz atın. " : "") +
      "Yanlış ya da eksik bir şey varsa ayrıntılı listeden düzeltebilirsiniz.";
    $("summaryAskActions").classList.remove("hidden");
    $("summaryAskDone").classList.add("hidden");
  }
}

function answerSummaryAsk(correct) {
  if (correct) {
    $("summaryAskActions").classList.add("hidden");
    $("summaryAskDone").classList.remove("hidden");
    const form = document.querySelector(".confirm-form-card");
    form.scrollIntoView({ behavior: "smooth", block: "center" });
    form.classList.add("flash");
    setTimeout(() => form.classList.remove("flash"), 1600);
  } else {
    const det = document.querySelector(".confirm-details");
    det.open = true;
    det.scrollIntoView({ behavior: "smooth", block: "start" });
  }
}

function renderFinalSummary(summary) {
  $("summaryIntro").textContent = summary.giris || SUMMARY_INTRO;
  const items = (summary.bolumler || []).flatMap((b) => b.maddeler || []);
  // Eski bicimde kaydedilmis ozetlerde teyitsiz maddeler ayri listede durur; onlari da bolumlerine kat
  for (const m of summary.teyit_maddeleri || []) {
    if (!items.some((x) => x.kategori === m.kategori && x.metin === m.metin)) items.push(m);
  }
  renderSummaryItems(items, true);
  const err = summary.telemetry && summary.telemetry.hata;
  setSummaryStatus(err ? "error" : "done", err ? "Bazı maddeler listedeki haliyle gösteriliyor." : "");
  updateSummaryStaleBar();
}

function updateSummaryStaleBar() {
  if (!state.active) return;
  const streaming = state.summaryStreamingSid === state.active.session_id;
  const show = !streaming && Boolean(state.active.customer_summary) && Boolean(state.active.summary_stale);
  $("summaryStaleText").textContent = "Listede değişiklik yaptınız; özet eski listeye göre.";
  $("summaryStaleBar").classList.toggle("hidden", !show);
}

async function ensureCustomerSummary(force = false) {
  if (!state.active) return;
  const sid = state.active.session_id;
  const cached = state.active.customer_summary;
  if (!force && cached && !state.active.summary_stale) {
    renderFinalSummary(cached);
    return;
  }
  if (state.summaryStreamingSid === sid) return state.summaryPromise;

  state.summaryStreamingSid = sid;
  state.summaryItems = [];
  $("summaryIntro").textContent = SUMMARY_INTRO;
  renderSummaryItems([]);
  setSummaryStatus("running", "Özetiniz hazırlanıyor...");
  updateSummaryStaleBar();
  updateBgBanner();

  state.summaryPromise = (async () => {
    try {
      const res = await fetch(`/api/sessions/${sid}/summary/stream`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ force }),
      });
      if (!res.ok) {
        const err = await res.json().catch(() => ({}));
        throw new Error(err.detail || `HTTP ${res.status}`);
      }
      await readSSE(res, (ev, data) => {
        if (!state.active || state.active.session_id !== sid) return;
        if (ev === "waiting") {
          setSummaryStatus("running", data.message || "Sırada bekliyor...");
        } else if (ev === "started") {
          setSummaryStatus("running", "Özetiniz hazırlanıyor...");
        } else if (ev === "madde") {
          state.summaryItems.push(data);
          renderSummaryItems(state.summaryItems);
        } else if (ev === "done") {
          state.active.customer_summary = data.summary;
          state.active.summary_stale = false;
          renderFinalSummary(data.summary);
        }
      });
    } catch (err) {
      if (state.active && state.active.session_id === sid) {
        setSummaryStatus("error", `Özet hazırlanamadı: ${err.message}`);
        $("summaryStaleText").textContent = "Özeti tekrar denemek ister misiniz?";
        $("summaryStaleBar").classList.remove("hidden");
      }
    } finally {
      if (state.summaryStreamingSid === sid) state.summaryStreamingSid = null;
      updateBgBanner();
    }
  })();
  return state.summaryPromise;
}

/* ---------- Background Report & Polling ---------- */
async function triggerBackgroundReport(force = false) {
  if (!state.active) return;
  const sid = state.active.session_id;
  const mode = $("reportModeSelect").value || "verified_fast";
  try {
    state.reportStartTs = Date.now();
    const res = await api(`/api/sessions/${sid}/report/start`, {
      method: "POST",
      body: JSON.stringify({ mode, force }),
    });
    state.active.report_status = res.status;
    state.active.report_stage = res.stage;
    state.active.report_mode = res.mode;
    state.active.report_stale = Boolean(res.report_stale);
    updateBgBanner();
    renderReportState();
    if (res.status === "running") {
      startReportPolling();
    }
  } catch (err) {
    state.active.report_status = "error";
    state.active.report_error = err.message;
    updateBgBanner();
    renderReportState();
  }
}

function startReportPolling() {
  stopPolling();
  if (!state.reportStartTs) state.reportStartTs = Date.now();
  state.pollTimer = setInterval(async () => {
    if (!state.active) return stopPolling();
    const sid = state.active.session_id;
    try {
      const r = await api(`/api/sessions/${sid}/report`);
      state.active.report_status = r.status;
      state.active.report_stage = r.stage;
      state.active.report_mode = r.mode;
      state.active.report_stale = Boolean(r.report_stale);
      state.active.report = r.report;
      state.active.report_error = r.error;

      updateBgBanner();
      renderReportState();

      if (r.status === "done" || r.status === "error") {
        stopPolling();
        refreshSessions();
      }
    } catch {}
  }, 1500);
}

function stopPolling() {
  if (state.pollTimer) {
    clearInterval(state.pollTimer);
    state.pollTimer = null;
  }
}

function updateBgBanner() {
  if (!state.active) return;
  const st = state.active.report_status;
  const stage = state.active.report_stage || "";
  const banner = $("bgReportBanner");
  const spin = $("bgSpinner");
  const title = $("bgBannerTitle");
  const sub = $("bgBannerStage");
  const elapsedEl = $("bgElapsed");
  const tabBadge = $("reportTabBadge");

  const secs = state.reportStartTs ? Math.max(0, Math.round((Date.now() - state.reportStartTs) / 1000)) : 0;

  if (st === "running") {
    banner.className = "bg-banner bg-banner-running";
    spin.classList.remove("hidden");
    title.textContent = state.active.report_stale
      ? "Liste düzenlendi — rapor güncel listeyle yenilenecek..."
      : "Arka planda teknik raporunuz hazırlanıyor...";
    sub.textContent = stage || "Siz özeti kontrol ederken User Story ve gizli gereksinimler üretiliyor.";
    elapsedEl.textContent = `${secs} sn`;
    tabBadge.textContent = "...";
    tabBadge.className = "mini-badge running";
  } else if (st === "done" && state.active.report_stale) {
    banner.className = "bg-banner bg-banner-running";
    spin.classList.add("hidden");
    title.textContent = "Kontrol listesi güncellendi — rapor güncel değil";
    sub.textContent = "Aşağıdan 'Onayla ve Teknik Raporu Gör' dediğinizde güncel listeye göre otomatik yeniden üretilecektir.";
    elapsedEl.textContent = "Güncelleme Gerekli";
    tabBadge.textContent = "!";
    tabBadge.className = "mini-badge running";
  } else if (st === "done") {
    banner.className = "bg-banner bg-banner-done";
    spin.classList.add("hidden");
    const wall = state.active.report?.telemetry?.total_wall_s;
    title.textContent = "Teknik raporunuz arka planda hazırlandı ✓";
    sub.textContent = "Aşağıdan teyit edip tek tıkla 0 saniyede raporu görüntüleyebilirsiniz.";
    elapsedEl.textContent = wall ? `${wall} sn` : "Hazır";
    tabBadge.textContent = "✓";
    tabBadge.className = "mini-badge";
  } else if (st === "error") {
    banner.className = "bg-banner bg-banner-err";
    spin.classList.add("hidden");
    title.textContent = "Rapor hazırlanırken hata oluştu";
    sub.textContent = state.active.report_error || "Tekrar deneyebilirsiniz.";
    elapsedEl.textContent = "Hata";
    tabBadge.classList.add("hidden");
  } else if (state.summaryStreamingSid === state.active.session_id) {
    banner.className = "bg-banner bg-banner-running";
    spin.classList.remove("hidden");
    title.textContent = "Önce size sade bir özet hazırlıyoruz...";
    sub.textContent = "Özet bitince teknik rapor arka planda otomatik başlayacak.";
    elapsedEl.textContent = "";
    tabBadge.classList.add("hidden");
  } else {
    tabBadge.classList.add("hidden");
  }
}

function renderReportState() {
  if (!state.active) return;
  const st = state.active.report_status;
  const loading = $("reportLoadingCard");
  const errCard = $("reportErrorCard");
  const content = $("reportContent");

  const ready = st === "done" && state.active.report;
  $("btnDownloadMd").disabled = !ready;
  $("btnDownloadJson").disabled = !ready;
  $("btnPrintPdf").disabled = !ready;
  const staleBanner = $("reportStaleBanner");
  if (staleBanner) staleBanner.classList.toggle("hidden", !(ready && state.active.report_stale));

  if (st === "running") {
    loading.classList.remove("hidden");
    errCard.classList.add("hidden");
    content.classList.add("hidden");
    const stage = state.active.report_stage || "Model çalışıyor...";
    $("reportLoadingStage").textContent = stage;
    const m = stage.match(/^(\d)\/4/);
    const curStep = m ? Number(m[1]) : 1;
    loading.querySelectorAll(".step").forEach((s) => {
      const n = Number(s.dataset.step);
      s.classList.toggle("done", n < curStep);
      s.classList.toggle("active", n === curStep);
    });
    return;
  }

  if (st === "error") {
    loading.classList.add("hidden");
    content.classList.add("hidden");
    errCard.classList.remove("hidden");
    errCard.textContent = `Rapor oluşturulamadı: ${state.active.report_error || "Bilinmeyen hata"}`;
    return;
  }

  if (!ready) {
    loading.classList.add("hidden");
    errCard.classList.add("hidden");
    content.classList.add("hidden");
    return;
  }

  loading.classList.add("hidden");
  errCard.classList.add("hidden");
  content.classList.remove("hidden");

  const rep = state.active.report;
  const tel = rep.telemetry || {};
  const stories = rep.user_stories || [];
  const hidden = rep.gizli_gereksinimler || [];
  const verifiedN = stories.filter((s) => s.kanit && s.kanit.dogrulandi).length;

  const modeLabels = {
    verified_fast: "4 Katman · Hızlı",
    verified_deep: "4 Katman · Derin",
    quick: "Temel Önizleme",
  };

  $("reportTelemetry").innerHTML = `
    <div class="metric-box"><span class="metric-label">User Story</span><span class="metric-value">${stories.length}</span></div>
    <div class="metric-box"><span class="metric-label">Doğrulanan Kanıt</span><span class="metric-value">${verifiedN}/${stories.length}</span></div>
    <div class="metric-box"><span class="metric-label">Gizli Gereksinim</span><span class="metric-value">${hidden.length}</span></div>
    <div class="metric-box"><span class="metric-label">Üretim Süresi</span><span class="metric-value">${tel.total_wall_s ?? "-"} sn</span></div>
    <div class="metric-box"><span class="metric-label">Çalışma Modu</span><span class="metric-value" style="font-size:0.9rem;">${modeLabels[state.active.report_mode] || "4 Katman"}</span></div>
  `;

  $("storyCountPill").textContent = `${stories.length} madde`;
  $("hiddenCountPill").textContent = `${hidden.length} gizli gereksinim`;

  $("storyList").innerHTML = stories
    .map((s) => {
      const k = s.kanit || {};
      const ok = Boolean(k.dogrulandi) && !Boolean(s.teyit_gerekli);
      const turnsTxt = (k.kaynak_turlar || []).map((n) => `Tur ${n}`).join(", ") || "Eşleşmedi";
      const evLabel = ok
        ? `✓ Müşteri Sözünden Doğrulandı (${turnsTxt})`
        : (k.dogrulandi ? `⚠ Anlamsal Teyit Gerekli (${turnsTxt})` : `⚠ Analist Teyidi Gerekli (${turnsTxt})`);
      const noteHtml = s.teyit_gerekli && k.not_bilgisi
        ? `<div class="evidence-meta" style="margin-top:4px;font-weight:500;">${escapeHtml(k.not_bilgisi)}</div>`
        : "";
      const evHtml = k.kanit
        ? `<div class="evidence-box ${ok ? "" : "unverified"}">
             <div class="evidence-meta">${evLabel}</div>
             <div>"${escapeHtml(k.kanit)}"</div>
             ${noteHtml}
           </div>`
        : "";
      return `
        <article class="story-card">
          <div class="story-head">
            <span class="story-id">${escapeHtml(s.id)}</span>
            <span class="pill pill-indigo">${escapeHtml(s.aktor)}</span>
            ${s.ek_kapsama_cagrisi ? `<span class="pill pill-green">Kapsama Döngüsüyle Eklendi</span>` : ""}
            ${s.teyit_gerekli ? `<span class="pill pill-warn">Teyit Gerekli</span>` : ""}
          </div>
          <p class="story-sentence">${escapeHtml(s.cumle)}</p>
          <ul class="ac-list">
            ${(s.kabul_kriterleri || []).map((ac) => `<li>${escapeHtml(ac)}</li>`).join("")}
          </ul>
          ${evHtml}
        </article>`;
    })
    .join("");

  $("hiddenList").innerHTML = hidden
    .map(
      (g) => `
      <article class="hidden-card">
        <div class="hidden-card-head">
          <span class="hidden-card-title">${escapeHtml(g.baslik)}</span>
          <span class="pill pill-amber">${escapeHtml(g.tetikleyici_kural || "kural")}</span>
        </div>
        <p>${escapeHtml(g.aciklama)}</p>
      </article>`
    )
    .join("");
}

/* ---------- Modal & Event Wiring ---------- */
function openNewModal() {
  $("newSessionModal").classList.remove("hidden");
  $("modalProjectName").focus();
}
function closeNewModal() {
  $("newSessionModal").classList.add("hidden");
}

function wireEvents() {
  $("btnNewSession").addEventListener("click", openNewModal);
  $("btnEmptyNew").addEventListener("click", openNewModal);
  $("btnCloseModal").addEventListener("click", closeNewModal);
  $("btnCancelModal").addEventListener("click", closeNewModal);

  document.querySelectorAll(".chip[data-sector]").forEach((ch) => {
    ch.addEventListener("click", () => {
      $("modalSector").value = ch.dataset.sector;
      $("modalProjectName").value = ch.dataset.name;
    });
  });

  $("newSessionForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    const proje_adi = $("modalProjectName").value.trim();
    const sektor = $("modalSector").value.trim();
    const rec = await api("/api/sessions", {
      method: "POST",
      body: JSON.stringify({ proje_adi, sektor }),
    });
    closeNewModal();
    $("newSessionForm").reset();
    await refreshSessions();
    await loadSession(rec.session_id, "chat");
  });

  const loadDemoHandler = async () => {
    const rec = await api("/api/sessions/demo", { method: "POST" });
    await refreshSessions();
    await loadSession(rec.session_id, "chat");
  };
  $("btnLoadDemo").addEventListener("click", loadDemoHandler);
  $("btnEmptyDemo").addEventListener("click", loadDemoHandler);

  document.querySelectorAll(".tab-btn").forEach((btn) => {
    btn.addEventListener("click", () => switchView(btn.dataset.view));
  });

  $("chatForm").addEventListener("submit", (e) => {
    e.preventDefault();
    sendChatMessage($("chatInput").value);
  });
  $("chatInput").addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      sendChatMessage($("chatInput").value);
    }
  });

  $("btnGoConfirm").addEventListener("click", () => switchView("confirm"));

  const saveConfirmation = async () => {
    const sid = state.active.session_id;
    await api(`/api/sessions/${sid}/confirm`, {
      method: "POST",
      body: JSON.stringify({
        musteri_adi: $("confName").value.trim(),
        oncelik: $("confPriority").value,
        ek_not: $("confNote").value.trim(),
        onaylandi: true,
      }),
    });
  };

  $("btnConfirmViewReport").addEventListener("click", async () => {
    await saveConfirmation();
    switchView("report");
  });

  $("btnConfirmFinishCustomer").addEventListener("click", async () => {
    await saveConfirmation();
    $("customerThankYou").classList.remove("hidden");
    $("customerThankYou").scrollIntoView({ behavior: "smooth" });
  });

  $("btnAnalystPeek").addEventListener("click", () => switchView("report"));
  $("btnRefreshSummary").addEventListener("click", () => ensureCustomerSummary(true));
  $("btnSummaryYes").addEventListener("click", () => answerSummaryAsk(true));
  $("btnSummaryFix").addEventListener("click", () => answerSummaryAsk(false));

  $("btnRegenReport").addEventListener("click", () => triggerBackgroundReport(true));
  const refreshStaleBtn = $("btnRefreshStaleReport");
  if (refreshStaleBtn) refreshStaleBtn.addEventListener("click", () => triggerBackgroundReport(true));
  $("btnDownloadMd").addEventListener("click", () => {
    window.location.href = `/api/sessions/${state.active.session_id}/report/export?fmt=md`;
  });
  $("btnDownloadJson").addEventListener("click", () => {
    window.location.href = `/api/sessions/${state.active.session_id}/report/export?fmt=json`;
  });
  $("btnPrintPdf").addEventListener("click", () => window.print());
}

/* ---------- Boot ---------- */
(async function init() {
  wireEvents();
  await checkHealth();
  await refreshSessions();
  setInterval(checkHealth, 15000);
})();
