(function () {
  const state = {
    view: "home",
    rawCsv: "",
    filename: "uploaded.csv",
    scenarioId: null,
    recommendedTwist: null,
    seeds: [],
    response: null,
    showAllRaw: false,
    rawFilter: "",
    logMode: "summary",
    logTypeFilter: "ALL",
    busy: false,
    loadingDepth: 0,
    loadingShownAt: 0,
  };

  const $ = (id) => document.getElementById(id);

  function escapeHtml(val) {
    return String(val ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function showToast(msg) {
    const el = $("toast");
    el.textContent = msg;
    el.classList.add("show");
    window.clearTimeout(state.toastTimer);
    state.toastTimer = window.setTimeout(() => el.classList.remove("show"), 2600);
  }

  function setLoadingProgress(progress) {
    const clamped = Math.max(0.08, Math.min(1, Number(progress) || 0.2));
    $("loading-bar-fill").style.transform = "scaleX(" + clamped + ")";
  }

  function showLoading(title, subtitle, filename, progress) {
    if (state.loadingDepth === 0) {
      state.loadingShownAt = performance.now();
    }
    state.loadingDepth += 1;
    $("loading-title").textContent = title || "Processing CSV...";
    $("loading-subtitle").textContent = subtitle || "Please wait...";
    $("loading-file").textContent = filename || "";
    setLoadingProgress(progress);
    const overlay = $("loading-overlay");
    overlay.classList.add("show");
    overlay.setAttribute("aria-hidden", "false");
  }

  function updateLoading(subtitle, progress) {
    if (subtitle) $("loading-subtitle").textContent = subtitle;
    if (progress !== undefined) setLoadingProgress(progress);
  }

  async function hideLoading() {
    state.loadingDepth = Math.max(0, state.loadingDepth - 1);
    if (state.loadingDepth > 0) return;
    setLoadingProgress(1);
    const elapsed = performance.now() - state.loadingShownAt;
    const remaining = Math.max(0, 180 - elapsed);
    if (remaining > 0) {
      await new Promise((resolve) => window.setTimeout(resolve, remaining));
    }
    if (state.loadingDepth > 0) return;
    const overlay = $("loading-overlay");
    overlay.classList.remove("show");
    overlay.setAttribute("aria-hidden", "true");
  }

  function toggleTheme() {
    const html = document.documentElement;
    const next = html.getAttribute("data-theme") === "dark" ? "light" : "dark";
    html.setAttribute("data-theme", next);
    try { localStorage.setItem("cleancsv_theme", next); } catch (_) { /* storage unavailable */ }
  }

  (function initTheme() {
    try {
      const saved = localStorage.getItem("cleancsv_theme");
      if (saved === "dark" || saved === "light") {
        document.documentElement.setAttribute("data-theme", saved);
      }
    } catch (_) { /* ignore */ }
  })();

  function navigate(targetView) {
    if (targetView !== "home" && !state.rawCsv.trim()) {
      showToast("Load a CSV file or pick a seed dataset first.");
      targetView = "home";
    }
    state.view = targetView;
    const homeEl = $("view-home");
    const shellEl = $("workspace-shell");
    const subviews = ["preview", "analysis", "report"];

    if (targetView === "home") {
      shellEl.classList.add("hidden");
      homeEl.classList.remove("hidden");
      homeEl.classList.remove("view-active");
      void homeEl.offsetWidth;
      homeEl.classList.add("view-active");
    } else {
      homeEl.classList.add("hidden");
      shellEl.classList.remove("hidden");
      for (const sv of subviews) {
        const node = $("view-" + sv);
        if (sv === targetView) {
          node.classList.remove("hidden");
          node.classList.remove("view-active");
          void node.offsetWidth;
          node.classList.add("view-active");
        } else {
          node.classList.add("hidden");
        }
      }
      const labels = {
        preview: "CleanCSV \u203A Data Preview",
        analysis: "CleanCSV \u203A Cleaning Analysis & Twist",
        report: "CleanCSV \u203A Cleaning Report",
      };
      $("breadcrumb-text").textContent = labels[targetView] || "CleanCSV";
    }

    document.querySelectorAll("[data-nav]").forEach((btn) => {
      btn.classList.toggle("active", btn.getAttribute("data-nav") === targetView);
    });
    $("sidebar").classList.remove("open");

    if (state.response && targetView !== "home") {
      renderAllWorkspace();
    }
  }

  function readPolicyFromUI() {
    return {
      date_order: $("pol-date-order").value,
      phone_format: $("pol-phone-fmt").value,
      name_case: $("pol-name-case").value,
      dedup_strategy: $("pol-dedup").value,
      drop_blank_rows: $("pol-drop-blank").checked,
      enable_ai_name_merge: $("pol-ai-names").checked,
      custom_twist_instruction: $("pol-twist").value.trim() || null,
    };
  }

  function parseRawCsvClient(csvText) {
    const clean = csvText.replace(/^\uFEFF/, "").replace(/\r\n/g, "\n").replace(/\r/g, "\n");
    const lines = clean.split("\n").filter((line, idx) => !(idx === clean.split("\n").length - 1 && line === ""));
    if (!lines.length) return { headers: [], rows: [] };
    const delim = [",", ";", "\t", "|"].reduce((best, d) =>
      (lines[0].split(d).length > lines[0].split(best).length ? d : best), ","
    );
    const parseLine = (line) => {
      const out = [];
      let cur = "";
      let inQ = false;
      for (let i = 0; i < line.length; i++) {
        const ch = line[i];
        if (ch === '"') {
          if (inQ && line[i + 1] === '"') { cur += '"'; i++; }
          else { inQ = !inQ; }
        } else if (ch === delim && !inQ) {
          out.push(cur);
          cur = "";
        } else {
          cur += ch;
        }
      }
      out.push(cur);
      return out;
    };
    const headers = parseLine(lines[0]).map((h, i) => h.trim() || ("Column_" + (i + 1)));
    const rows = lines.slice(1).map((line, i) => ({
      rowNum: i + 2,
      cells: parseLine(line),
    }));
    return { headers, rows };
  }

  function animateCount(el, targetValue, suffix) {
    const end = Number(targetValue) || 0;
    const startTime = performance.now();
    const duration = 420;
    function tick(now) {
      const t = Math.min(1, (now - startTime) / duration);
      const eased = 1 - Math.pow(1 - t, 3);
      el.textContent = Math.round(end * eased) + (suffix || "");
      if (t < 1) requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  }

  function renderDonut(cleanCircleId, issueCircleId, pctElId, cleanPct) {
    const circumference = 2 * Math.PI * 46;
    const clamped = Math.max(0, Math.min(100, cleanPct));
    const cleanLen = (clamped / 100) * circumference;
    const issueLen = ((100 - clamped) / 100) * circumference;

    const cleanCircle = $(cleanCircleId);
    const issueCircle = $(issueCircleId);
    cleanCircle.style.strokeDasharray = circumference.toFixed(2);
    issueCircle.style.strokeDasharray = circumference.toFixed(2);
    cleanCircle.style.strokeDashoffset = (circumference - cleanLen).toFixed(2);
    issueCircle.style.strokeDashoffset = (circumference - (cleanLen + issueLen)).toFixed(2);
    animateCount($(pctElId), clamped, "%");
  }

  function sparkCardHtml(count, title, subtitle, tintClass, strokeColor) {
    return (
      '<div class="kpi-card ' + tintClass + '">' +
      '  <div>' +
      '    <div class="kpi-val tabular">' + count + '</div>' +
      '    <div class="kpi-label">' + escapeHtml(title) + '</div>' +
      '    <div class="kpi-meta">' + escapeHtml(subtitle) + '</div>' +
      '  </div>' +
      '  <svg width="68" height="30" viewBox="0 0 68 30" fill="none" aria-hidden="true">' +
      '    <path d="M4 24 C16 22, 22 10, 34 14 C44 17, 54 6, 64 8" stroke="' + strokeColor + '" stroke-width="2.5" stroke-linecap="round"/>' +
      '  </svg>' +
      '</div>'
    );
  }

  function renderRawTable() {
    const parsed = parseRawCsvClient(state.rawCsv);
    const q = state.rawFilter.trim().toLowerCase();
    const filtered = q
      ? parsed.rows.filter((r) => r.cells.some((c) => c.toLowerCase().includes(q)))
      : parsed.rows;
    const visible = state.showAllRaw ? filtered : filtered.slice(0, 200);
    const headCells = ['<th>#</th>'].concat(parsed.headers.map((h) => '<th>' + escapeHtml(h) + '</th>')).join("");
    const bodyRows = visible.map((r) => {
      const isBlank = r.cells.every((c) => c.trim() === "");
      const cols = parsed.headers.map((_, idx) => {
        const val = r.cells[idx] ?? "";
        return val.trim() === ""
          ? '<td class="cell-empty">[empty]</td>'
          : '<td title="' + escapeHtml(val) + '">' + escapeHtml(val) + '</td>';
      }).join("");
      return '<tr style="' + (isBlank ? 'background:var(--tint-rose-bg);' : '') + '"><td class="mono tabular">' + r.rowNum + '</td>' + cols + '</tr>';
    }).join("");
    $("raw-table-wrap").innerHTML =
      '<table><thead><tr>' + headCells + '</tr></thead><tbody>' +
      (bodyRows || '<tr><td colspan="' + (parsed.headers.length + 1) + '" class="cell-empty">No matching rows</td></tr>') +
      '</tbody></table>';
    $("raw-show-all-btn").textContent = state.showAllRaw ? "Show Top 200" : "Show All (" + filtered.length + ")";
  }

  function renderCleanedTable(resp) {
    const headCells = ['<th>#</th>'].concat(resp.headers.map((h) => '<th>' + escapeHtml(h) + '</th>')).join("");
    const changedCols = new Set(resp.changes.map((c) => c.column_name));
    const rowsHtml = resp.cleaned_rows.slice(0, 200).map((rowObj, idx) => {
      const tds = resp.headers.map((h) => {
        const val = rowObj[h] ?? "";
        if (val === "") return '<td class="cell-empty">[empty]</td>';
        const cls = changedCols.has(h) ? ' class="cell-changed"' : "";
        return '<td' + cls + ' title="' + escapeHtml(val) + '">' + escapeHtml(val) + '</td>';
      }).join("");
      return '<tr><td class="mono tabular">' + (idx + 1) + '</td>' + tds + '</tr>';
    }).join("");
    $("cleaned-table-wrap").innerHTML =
      '<table><thead><tr>' + headCells + '</tr></thead><tbody>' +
      (rowsHtml || '<tr><td colspan="' + (resp.headers.length + 1) + '" class="cell-empty">No rows remaining</td></tr>') +
      '</tbody></table>';
  }

  function renderChangesLog(resp) {
    const filterSelect = $("log-type-filter");
    if (state.logMode === "summary") {
      filterSelect.classList.add("hidden");
      const groups = {};
      for (const ch of resp.changes) {
        groups[ch.change_type] = (groups[ch.change_type] || 0) + 1;
      }
      const labels = {
        DUPLICATE_ROW_REMOVED: ["Duplicate Rows Removed", "Merged & dropped redundant submissions"],
        DUPLICATE_FIELD_BACKFILLED: ["Missing Fields Backfilled", "Recovered empty cells from duplicate rows"],
        BLANK_ROW_REMOVED: ["Blank Rows Removed", "Dropped empty or delimiter-only lines"],
        DATE_NORMALIZED: ["Date Format Standardized", "Converted mixed dates to ISO format"],
        AMBIGUOUS_DATE_RESOLVED: ["Ambiguous Dates Resolved", "Resolved dual-valid dates with warning"],
        PHONE_NORMALIZED: ["Phone Numbers Standardized", "Normalized +91, 0-prefix, and 10-digit formats"],
        NAME_CASE_WHITESPACE_FIXED: ["Name Spacing & Casing Fixed", "Trimmed spaces and unified letter case"],
        NAME_SPELLING_CANONICALIZED: ["Name Spelling Variations Merged", "Canonicalized typo/phonetic clusters"],
        EMAIL_NORMALIZED: ["Email Addresses Cleaned", "Lowercased and trimmed email values"],
        WHITESPACE_TRIMMED: ["Whitespace Trimmed", "Removed extra spaces in text cells"],
        TWIST_RULE_APPLIED: ["Live Twist Rule Applied", "Executed custom sprint rule mutations"],
        INVALID_VALUE_FLAGGED: ["Invalid Values Flagged", "Preserved malformed values without guessing"],
      };
      const entries = Object.entries(groups);
      const rowsHtml = entries.map(([ctype, count], idx) => {
        const meta = labels[ctype] || [ctype, "Automated normalization"];
        return (
          '<tr><td class="mono tabular">' + (idx + 1) + '</td>' +
          '<td><strong>' + escapeHtml(meta[0]) + '</strong></td>' +
          '<td style="color:var(--text-secondary);">' + escapeHtml(meta[1]) + '</td>' +
          '<td class="tabular"><span class="pill pill-emerald">' + count + '</span></td></tr>'
        );
      }).join("");
      $("changes-table-wrap").innerHTML =
        '<table><thead><tr><th>#</th><th>Action</th><th>Details</th><th>Count</th></tr></thead><tbody>' +
        (rowsHtml || '<tr><td colspan="4" class="cell-empty">No modifications required — dataset is already clean.</td></tr>') +
        '</tbody></table>';
      return;
    }

    filterSelect.classList.remove("hidden");
    const uniqueTypes = Array.from(new Set(resp.changes.map((c) => c.change_type)));
    const currentFilter = state.logTypeFilter;
    filterSelect.innerHTML = '<option value="ALL">All Types (' + resp.changes.length + ')</option>' +
      uniqueTypes.map((t) => '<option value="' + escapeHtml(t) + '"' + (t === currentFilter ? ' selected' : '') + '>' + escapeHtml(t) + '</option>').join("");

    const filtered = currentFilter === "ALL"
      ? resp.changes
      : resp.changes.filter((c) => c.change_type === currentFilter);

    const rowsHtml = filtered.slice(0, 200).map((ch) =>
      '<tr>' +
      '<td class="mono tabular">' + escapeHtml(ch.change_id) + '</td>' +
      '<td class="mono tabular">R' + ch.source_row_number + '</td>' +
      '<td><strong>' + escapeHtml(ch.column_name) + '</strong></td>' +
      '<td class="mono" title="' + escapeHtml(ch.before_value) + ' -> ' + escapeHtml(ch.after_value) + '">' +
      escapeHtml(ch.before_value || "[empty]") + ' &rarr; <span style="color:var(--accent-primary);font-weight:700;">' + escapeHtml(ch.after_value) + '</span></td>' +
      '<td title="' + escapeHtml(ch.reason) + '">' + escapeHtml(ch.reason) + '</td>' +
      '</tr>'
    ).join("");
    $("changes-table-wrap").innerHTML =
      '<table><thead><tr><th>ID</th><th>Row</th><th>Column</th><th>Before &rarr; After</th><th>Reason</th></tr></thead><tbody>' +
      (rowsHtml || '<tr><td colspan="5" class="cell-empty">No matching change records.</td></tr>') +
      '</tbody></table>';
  }

  function renderAllWorkspace() {
    const resp = state.response;
    if (!resp) return;
    const s = resp.summary;
    const rawBytes = new Blob([state.rawCsv]).size;
    const cleanBytes = new Blob([resp.cleaned_csv]).size;
    const fmtKb = (b) => (b < 1024 ? b + " B" : (b / 1024).toFixed(1) + " KB");

    $("mode-badge").textContent = "MODE: " + resp.execution_mode;
    $("pv-filename").textContent = state.filename;
    $("pv-filesize").textContent = fmtKb(rawBytes) + " \u00B7 " + s.raw_row_count + " rows";
    $("pv-dup-count").textContent = s.duplicate_rows_removed;
    $("pv-blank-count").textContent = s.blank_rows_removed + s.invalid_values_flagged;
    $("pv-date-count").textContent = s.dates_normalized;
    $("pv-phone-count").textContent = s.phones_normalized;
    $("pv-name-count").textContent = s.names_canonicalized;
    $("pv-col-summary").textContent = resp.column_profiles.length + " columns profiled dynamically";

    const totalCells = Math.max(1, s.raw_row_count * resp.headers.length);
    const issueCells = Math.min(totalCells, s.total_changes);
    const rawQualityPct = Math.max(12, Math.round(((totalCells - issueCells) / totalCells) * 100));
    const postQualityPct = Math.max(85, Math.min(100, Math.round(((totalCells - s.invalid_values_flagged) / totalCells) * 100)));

    $("pv-clean-ratio").textContent = rawQualityPct + "%";
    $("pv-issue-ratio").textContent = (100 - rawQualityPct) + "%";
    renderDonut("pv-donut-clean", "pv-donut-issue", "pv-quality-pct", rawQualityPct);
    $("pv-insight-note").textContent =
      "Detected " + s.total_changes + " cleanups across " + resp.headers.length + " columns (" +
      s.ambiguous_dates_resolved + " ambiguous date" + (s.ambiguous_dates_resolved === 1 ? "" : "s") + ").";

    renderRawTable();

    const issueCards = [
      { title: "Duplicate Rows", desc: s.duplicate_rows_removed + " duplicate entries merged/removed.", tint: "tint-blue", type: "DUPLICATE_ROW_REMOVED" },
      { title: "Blank & Invalid", desc: s.blank_rows_removed + " blank rows dropped; " + s.invalid_values_flagged + " flagged.", tint: "tint-rose", type: "BLANK_ROW_REMOVED" },
      { title: "Date Formats", desc: s.dates_normalized + " dates unified (" + s.ambiguous_dates_resolved + " ambiguous).", tint: "tint-violet", type: "DATE_NORMALIZED" },
      { title: "Phone & Names", desc: s.phones_normalized + " phones + " + s.names_canonicalized + " names standardized.", tint: "tint-emerald", type: "PHONE_NORMALIZED" },
    ];
    $("detected-issues-grid").innerHTML = issueCards.map((c) =>
      '<div class="kpi-card ' + c.tint + '" style="flex-direction:column; align-items:flex-start;">' +
      '  <div style="font-weight:700; font-size:14px;">' + escapeHtml(c.title) + '</div>' +
      '  <div style="font-size:12.5px; color:var(--text-secondary);">' + escapeHtml(c.desc) + '</div>' +
      '  <button class="btn btn-secondary btn-sm" type="button" data-jump-log="' + c.type + '">Inspect Changes &rarr;</button>' +
      '</div>'
    ).join("");
    document.querySelectorAll("[data-jump-log]").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.logMode = "cells";
        state.logTypeFilter = btn.getAttribute("data-jump-log") || "ALL";
        $("log-mode-summary").classList.remove("active");
        $("log-mode-cells").classList.add("active");
        navigate("report");
      });
    });

    // Analysis view
    const sparkHtml =
      sparkCardHtml(s.duplicate_rows_removed, "Duplicate Rows", "Merged cleanly", "tint-blue", "#2563eb") +
      sparkCardHtml(s.blank_rows_removed + s.invalid_values_flagged, "Blanks & Flagged", "No data guessed", "tint-rose", "#dc2626") +
      sparkCardHtml(s.dates_normalized, "Date Fixes", s.ambiguous_dates_resolved + " ambiguous warned", "tint-violet", "#7c3aed") +
      sparkCardHtml(s.phones_normalized, "Phone Fixes", "Standardized format", "tint-emerald", "#059669");
    $("analysis-spark-kpis").innerHTML = sparkHtml;
    $("report-spark-kpis").innerHTML = sparkHtml;

    $("an-score-pill").textContent = "Overall Score " + postQualityPct + "/100";
    renderDonut("an-donut-clean", "an-donut-issue", "an-quality-pct", postQualityPct);
    $("an-profile-list").innerHTML = resp.column_profiles.slice(0, 5).map((p) =>
      '<div class="legend-row">' +
      '  <span>' + escapeHtml(p.column_name) + '</span>' +
      '  <span class="pill pill-neutral mono">' + escapeHtml(p.semantic_type) + (p.inferred_date_order ? ' (' + p.inferred_date_order + ')' : '') + '</span>' +
      '</div>'
    ).join("");

    const chartData = [
      { label: "Duplicates", before: s.duplicate_rows_removed, after: 0 },
      { label: "Blanks/Invalid", before: s.blank_rows_removed + s.invalid_values_flagged, after: s.invalid_values_flagged },
      { label: "Date Issues", before: s.dates_normalized, after: s.ambiguous_dates_resolved },
      { label: "Phone/Name", before: s.phones_normalized + s.names_canonicalized, after: 0 },
    ];
    const maxBar = Math.max(1, ...chartData.map((d) => Math.max(d.before, d.after)));
    $("before-after-chart").innerHTML = chartData.map((d) => {
      const hBefore = Math.max(6, Math.round((d.before / maxBar) * 114));
      const hAfter = Math.max(d.after > 0 ? 10 : 4, Math.round((d.after / maxBar) * 114));
      return (
        '<div class="bar-group">' +
        '  <div class="bar-pair">' +
        '    <div class="bar-col"><span class="bar-num tabular">' + d.before + '</span><div class="bar-rect bar-before" style="height:' + hBefore + 'px;"></div></div>' +
        '    <div class="bar-col"><span class="bar-num tabular">' + d.after + '</span><div class="bar-rect bar-after" style="height:' + hAfter + 'px;"></div></div>' +
        '  </div>' +
        '  <div class="bar-label">' + escapeHtml(d.label) + '</div>' +
        '</div>'
      );
    }).join("");

    const recBtn = $("apply-rec-twist-btn");
    if (state.recommendedTwist) {
      recBtn.classList.remove("hidden");
    } else {
      recBtn.classList.add("hidden");
    }

    // Report view
    $("rp-latency").textContent = s.latency_ms.toFixed(1) + " ms";
    $("rp-model").textContent = resp.model_used;
    $("rp-raw-rows").textContent = s.raw_row_count;
    $("rp-clean-rows").textContent = s.cleaned_row_count;
    $("rp-orig-size").textContent = fmtKb(rawBytes);
    $("rp-clean-size").textContent = fmtKb(cleanBytes);

    const ambCallout = $("ambiguity-callout");
    if (resp.warnings.length > 0) {
      ambCallout.classList.remove("hidden");
      $("amb-count-pill").textContent = resp.warnings.length + " warning" + (resp.warnings.length === 1 ? "" : "s");
      $("ambiguity-list").innerHTML = resp.warnings.map((w) =>
        '<div class="ambiguity-item">' +
        '<strong>Row ' + w.source_row_number + ' &middot; ' + escapeHtml(w.column_name) + ':</strong> ' +
        '<span class="mono">' + escapeHtml(w.raw_value) + '</span> &rarr; ' +
        '<span class="mono" style="font-weight:700;">' + escapeHtml(w.resolved_value) + '</span> ' +
        '(Alternative: <span class="mono">' + escapeHtml(w.alternative_interpretations.join(", ")) + '</span>) &middot; ' +
        escapeHtml(w.resolution_basis) +
        '</div>'
      ).join("");
    } else {
      ambCallout.classList.add("hidden");
    }

    renderChangesLog(resp);
    renderCleanedTable(resp);
  }

  async function runCleanPipeline(targetView) {
    if (!state.rawCsv.trim() || state.busy) return;
    state.busy = true;
    const cleanBtns = [$("preview-clean-cta"), $("run-clean-btn"), $("apply-clean-btn")];
    cleanBtns.forEach((b) => { if (b) b.disabled = true; });
    try {
      const hasTwist = Boolean($("pol-twist").value.trim());
      showLoading(
        hasTwist ? "Applying Twist & Cleaning..." : "Cleaning CSV Data...",
        hasTwist
          ? "Running hybrid rules + Gemini twist patch..."
          : "Normalizing dates, phones, names & duplicates...",
        state.filename,
        0.55
      );
      const payload = {
        raw_csv: state.rawCsv,
        scenario_id: state.scenarioId,
        policy: readPolicyFromUI(),
        force_mock: $("pol-force-mock").checked,
      };
      const res = await fetch("/api/clean", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      if (!res.ok) {
        const errBody = await res.json().catch(() => ({ detail: "Cleaning failed" }));
        throw new Error(errBody.detail || "Cleaning failed");
      }
      updateLoading("Compiling audit report...", 0.92);
      state.response = await res.json();
      navigate(targetView || state.view);
      renderAllWorkspace();
    } catch (err) {
      showToast("Error: " + err.message);
    } finally {
      state.busy = false;
      cleanBtns.forEach((b) => { if (b) b.disabled = false; });
      await hideLoading();
    }
  }

  async function loadSeedScenario(scenarioId) {
    try {
      showLoading("Loading Seed Dataset...", "Fetching sample CSV...", scenarioId, 0.30);
      const res = await fetch("/api/seeds/" + encodeURIComponent(scenarioId));
      if (!res.ok) throw new Error("Failed to load preset");
      const data = await res.json();
      state.rawCsv = data.raw_csv;
      state.filename = data.scenario.filename;
      state.scenarioId = data.scenario.scenario_id;
      state.recommendedTwist = data.scenario.recommended_twist || null;
      $("pol-twist").value = "";
      updateLoading("Profiling columns & running cleaner...", 0.70);
      await runCleanPipeline("preview");
      showToast("Loaded " + data.scenario.title);
    } catch (err) {
      showToast("Error: " + err.message);
    } finally {
      await hideLoading();
    }
  }

  async function initSeeds() {
    try {
      const res = await fetch("/api/seeds");
      state.seeds = await res.json();
      $("seed-status-note").textContent = state.seeds.length + " presets ready";
      $("seed-presets-grid").innerHTML = state.seeds.map((s) =>
        '<button class="seed-btn" type="button" data-seed="' + escapeHtml(s.scenario_id) + '">' +
        '  <span class="seed-btn-title">' + escapeHtml(s.title) + '</span>' +
        '  <span class="seed-btn-desc">' + escapeHtml(s.description) + '</span>' +
        '</button>'
      ).join("");
      document.querySelectorAll("[data-seed]").forEach((btn) => {
        btn.addEventListener("click", () => loadSeedScenario(btn.getAttribute("data-seed")));
      });
    } catch (_) {
      $("seed-status-note").textContent = "Presets unavailable";
    }
  }

  async function handleFileUpload(file) {
    if (!file) return;
    if (file.size > 2 * 1024 * 1024) {
      showToast("File exceeds 2MB limit.");
      return;
    }
    const filename = file.name || "uploaded.csv";
    try {
      showLoading("Uploading CSV...", "Reading file contents...", filename, 0.25);
      state.rawCsv = await file.text();
      state.filename = filename;
      state.scenarioId = null;
      state.recommendedTwist = null;
      if (!state.rawCsv.trim()) {
        showToast("Uploaded CSV file is empty.");
        return;
      }
      updateLoading("Profiling columns & running cleaner...", 0.65);
      await runCleanPipeline("preview");
      showToast("Analyzed " + state.filename);
    } catch (err) {
      showToast("Error reading file: " + err.message);
    } finally {
      await hideLoading();
    }
  }

  // Wire events
  $("home-theme-btn").addEventListener("click", toggleTheme);
  $("shell-theme-btn").addEventListener("click", toggleTheme);
  $("mobile-menu-btn").addEventListener("click", () => $("sidebar").classList.toggle("open"));
  $("load-another-btn").addEventListener("click", () => navigate("home"));
  $("hero-get-started").addEventListener("click", () => {
    if (state.rawCsv.trim()) navigate("preview");
    else if (state.seeds.length) loadSeedScenario(state.seeds[0].scenario_id);
    else $("dropzone-area").click();
  });

  document.querySelectorAll("[data-nav]").forEach((btn) => {
    btn.addEventListener("click", () => navigate(btn.getAttribute("data-nav")));
  });

  const dropzone = $("dropzone-area");
  const fileInput = $("csv-file-input");
  dropzone.addEventListener("click", (e) => {
    if (e.target.closest("#toggle-paste-btn")) return;
    fileInput.click();
  });
  dropzone.addEventListener("keydown", (e) => {
    if (e.key === "Enter" || e.key === " ") { e.preventDefault(); fileInput.click(); }
  });
  dropzone.addEventListener("dragover", (e) => { e.preventDefault(); dropzone.classList.add("dragover"); });
  dropzone.addEventListener("dragleave", () => dropzone.classList.remove("dragover"));
  dropzone.addEventListener("drop", (e) => {
    e.preventDefault();
    dropzone.classList.remove("dragover");
    if (e.dataTransfer.files && e.dataTransfer.files[0]) handleFileUpload(e.dataTransfer.files[0]);
  });
  fileInput.addEventListener("change", () => {
    if (fileInput.files && fileInput.files[0]) handleFileUpload(fileInput.files[0]);
    fileInput.value = "";
  });

  $("toggle-paste-btn").addEventListener("click", (e) => {
    e.stopPropagation();
    $("paste-panel").classList.toggle("hidden");
  });
  $("analyze-pasted-btn").addEventListener("click", async () => {
    const text = $("paste-csv-textarea").value;
    if (!text.trim()) { showToast("Paste CSV text first."); return; }
    state.rawCsv = text;
    state.filename = "pasted_unseen.csv";
    state.scenarioId = null;
    state.recommendedTwist = null;
    await runCleanPipeline("preview");
  });

  $("raw-table-search").addEventListener("input", (e) => {
    state.rawFilter = e.target.value;
    renderRawTable();
  });
  $("raw-show-all-btn").addEventListener("click", () => {
    state.showAllRaw = !state.showAllRaw;
    renderRawTable();
  });

  $("preview-clean-cta").addEventListener("click", () => runCleanPipeline("report"));
  $("run-clean-btn").addEventListener("click", () => runCleanPipeline("report"));
  $("apply-clean-btn").addEventListener("click", () => runCleanPipeline("report"));
  $("apply-rec-twist-btn").addEventListener("click", () => {
    if (state.recommendedTwist) {
      $("pol-twist").value = state.recommendedTwist;
      showToast("Applied recommended Twist rule.");
    }
  });

  $("log-mode-summary").addEventListener("click", () => {
    state.logMode = "summary";
    $("log-mode-summary").classList.add("active");
    $("log-mode-cells").classList.remove("active");
    if (state.response) renderChangesLog(state.response);
  });
  $("log-mode-cells").addEventListener("click", () => {
    state.logMode = "cells";
    $("log-mode-cells").classList.add("active");
    $("log-mode-summary").classList.remove("active");
    if (state.response) renderChangesLog(state.response);
  });
  $("log-type-filter").addEventListener("change", (e) => {
    state.logTypeFilter = e.target.value;
    if (state.response) renderChangesLog(state.response);
  });

  function triggerDownload(filename, content, mime) {
    const blob = new Blob([content], { type: mime });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    a.remove();
    URL.revokeObjectURL(url);
  }

  $("download-csv-btn").addEventListener("click", () => {
    if (!state.response) return;
    const base = state.filename.replace(/\.csv$/i, "");
    triggerDownload(base + "_cleaned.csv", state.response.cleaned_csv, "text/csv;charset=utf-8");
    showToast("Downloaded cleaned CSV.");
  });
  $("download-json-btn").addEventListener("click", () => {
    if (!state.response) return;
    const base = state.filename.replace(/\.csv$/i, "");
    triggerDownload(base + "_audit_report.json", JSON.stringify(state.response, null, 2), "application/json");
    showToast("Downloaded full JSON audit report.");
  });
  $("copy-csv-btn").addEventListener("click", async () => {
    if (!state.response) return;
    try {
      await navigator.clipboard.writeText(state.response.cleaned_csv);
      showToast("Cleaned CSV copied to clipboard.");
    } catch (_) {
      showToast("Clipboard unavailable — use Download Cleaned CSV.");
    }
  });

  initSeeds();
})();
