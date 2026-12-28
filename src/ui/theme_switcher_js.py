"""Client-side Components v2 markup and JavaScript for native Light/Dark theme switching."""

from __future__ import annotations

THEME_SYNC_HTML = '<div class="bot-dash-theme-sync" aria-hidden="true"></div>'
THEME_SYNC_CSS = ".bot-dash-theme-sync { display: none !important; height: 0 !important; }"

THEME_SWITCH_HTML = (
    '<div class="bot-theme-switch" role="radiogroup" aria-label="Color theme">'
    '<button type="button" class="bot-theme-opt" role="radio" '
    'aria-checked="false" tabindex="-1" data-theme-target="light" title="Switch to light theme">'
    '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<circle cx="12" cy="12" r="4"></circle>'
    '<path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41'
    'M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"></path>'
    "</svg>"
    "<span>Light</span>"
    "</button>"
    '<button type="button" class="bot-theme-opt" role="radio" '
    'aria-checked="true" tabindex="0" data-theme-target="dark" title="Switch to dark theme">'
    '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path>'
    "</svg>"
    "<span>Dark</span>"
    "</button>"
    "</div>"
)

THEME_SWITCH_CSS = (
    ".bot-theme-switch { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); "
    "width: 100%; box-sizing: border-box; }"
)

THEME_BRIDGE_JS = """
export default function(component) {
  const { data, parentElement } = component;
  const FALLBACK_KEY = "bot_dashboard_theme_fallback";
  const VALID = new Set(["light", "dark"]);
  const mode = data && typeof data === "object" ? String(data.mode || "sync") : "sync";

  if (mode === "sync") {
    try {
      const c = parentElement?.closest?.('[data-testid="stElementContainer"]');
      if (c) {
        c.style.display = "none";
        c.style.margin = "0";
        c.style.padding = "0";
        c.style.height = "0";
      }
    } catch (_) {}
  }

  function normalizeTheme(val) {
    const low = String(val || "").trim().toLowerCase();
    return VALID.has(low) ? low : null;
  }

  function parseRgbLuminance(colorStr) {
    const m = String(colorStr || "").match(/rgba?\\((\\d+),\\s*(\\d+),\\s*(\\d+)/i);
    if (!m) return null;
    const r = Number(m[1]) / 255;
    const g = Number(m[2]) / 255;
    const b = Number(m[3]) / 255;
    return 0.2126 * r + 0.7152 * g + 0.0722 * b;
  }

  function readStoredTheme() {
    try {
      const nativeKey = `stActiveTheme-${window.location.pathname}-v2`;
      const raw = window.localStorage?.getItem(nativeKey);
      if (raw) {
        const parsed = JSON.parse(raw);
        const norm = normalizeTheme(parsed);
        if (norm) return norm;
      }
    } catch (_) {}
    try {
      const fb = normalizeTheme(window.localStorage?.getItem(FALLBACK_KEY));
      if (fb) return fb;
    } catch (_) {}
    try {
      return window.matchMedia("(prefers-color-scheme: light)").matches ? "light" : "dark";
    } catch (_) {
      return "dark";
    }
  }

  function detectActiveTheme() {
    const menuBtn = document.querySelector('[data-testid="stMainMenuButton"]');
    if (menuBtn) {
      try { window.localStorage?.removeItem(FALLBACK_KEY); } catch (_) {}
    }
    const app = document.querySelector('[data-testid="stApp"]');
    if (app) {
      const cs = window.getComputedStyle(app);
      const scheme = normalizeTheme(cs.colorScheme);
      if (scheme) return scheme;
      const lum = parseRgbLuminance(cs.backgroundColor);
      if (lum !== null) return lum > 0.5 ? "light" : "dark";
    }
    return readStoredTheme();
  }

  function syncThemeState(forcedMode) {
    const resolved = normalizeTheme(forcedMode) || detectActiveTheme();
    document.documentElement.dataset.botTheme = resolved;
    document.documentElement.style.colorScheme = resolved;
    const opts = document.querySelectorAll(".bot-theme-opt[data-theme-target]");
    for (let i = 0; i < opts.length; i += 1) {
      const btn = opts[i];
      const active = btn.getAttribute("data-theme-target") === resolved;
      btn.setAttribute("aria-checked", active ? "true" : "false");
      btn.tabIndex = active ? 0 : -1;
    }
  }

  function bindGlobalObserver() {
    if (window.__botThemeObserverBound) return;
    window.__botThemeObserverBound = true;
    let rafId = 0;
    const scheduleSync = () => {
      if (window.__botThemeSwitching || rafId) return;
      rafId = requestAnimationFrame(() => {
        rafId = 0;
        if (!window.__botThemeSwitching) syncThemeState();
      });
    };
    const obs = new MutationObserver(scheduleSync);
    if (document.head) {
      obs.observe(document.head, { childList: true });
    }
    const app = document.querySelector('[data-testid="stApp"]');
    if (app) {
      obs.observe(app, { attributes: true, attributeFilter: ["class", "style"] });
      window.__botThemeAppObserved = true;
    } else {
      const bodyObs = new MutationObserver(() => {
        const nextApp = document.querySelector('[data-testid="stApp"]');
        if (nextApp && !window.__botThemeAppObserved) {
          window.__botThemeAppObserved = true;
          obs.observe(nextApp, { attributes: true, attributeFilter: ["class", "style"] });
          bodyObs.disconnect();
          scheduleSync();
        }
      });
      if (document.body) bodyObs.observe(document.body, { childList: true, subtree: true });
    }
    try {
      const mq = window.matchMedia("(prefers-color-scheme: dark)");
      if (mq && mq.addEventListener) mq.addEventListener("change", scheduleSync);
    } catch (_) {}
  }

  function findThemeMenuItem(targetMode) {
    const label = targetMode === "light" ? "Light" : "Dark";
    const direct = document.querySelector(`[data-testid="stMainMenuItem-theme-${label}"]`);
    if (direct) return direct;
    const scope =
      document.querySelector('[data-testid="stThemeSwitcher"]') ||
      document.querySelector('[data-testid="stMainMenuPopover"]');
    if (!scope) return null;
    const radios = scope.querySelectorAll('[role="menuitemradio"]');
    for (let i = 0; i < radios.length; i += 1) {
      if (String(radios[i].textContent || "").trim().toLowerCase() === targetMode) {
        return radios[i];
      }
    }
    return null;
  }

  function applyNativeTheme(targetRaw, triggerEl) {
    const targetMode = normalizeTheme(targetRaw);
    if (!targetMode) return;
    if (detectActiveTheme() === targetMode) {
      syncThemeState(targetMode);
      return;
    }

    const menuBtn =
      document.querySelector('[data-testid="stMainMenuButton"]') ||
      document.querySelector('[data-testid="stMainMenu"] button');
    if (!menuBtn) {
      syncThemeState(targetMode);
      try { window.localStorage?.setItem(FALLBACK_KEY, targetMode); } catch (_) {}
      return;
    }

    const jobId = (Number(window.__botThemeSwitchJob) || 0) + 1;
    window.__botThemeSwitchJob = jobId;
    window.__botThemeSwitching = true;
    const wasOpen = menuBtn.getAttribute("aria-expanded") === "true";
    const htmlEl = document.documentElement;
    htmlEl.classList.add("bot-theme-menu-silenced");

    const finish = () => {
      if (window.__botThemeSwitchJob !== jobId) return;
      htmlEl.classList.remove("bot-theme-menu-silenced");
      window.__botThemeSwitching = false;
      syncThemeState(targetMode);
      if (triggerEl && typeof triggerEl.focus === "function") {
        try { triggerEl.focus({ preventScroll: true }); } catch (_) {}
      }
    };
    setTimeout(finish, 600);

    if (!wasOpen) {
      try { menuBtn.click(); } catch (_) { finish(); return; }
    }

    let attempts = 0;
    const poll = () => {
      if (window.__botThemeSwitchJob !== jobId) return;
      const item = findThemeMenuItem(targetMode);
      if (item) {
        try { item.click(); } catch (_) {}
        requestAnimationFrame(() => {
          if (window.__botThemeSwitchJob !== jobId) return;
          if (!wasOpen && menuBtn.getAttribute("aria-expanded") === "true") {
            try { menuBtn.click(); } catch (_) {}
          }
          requestAnimationFrame(finish);
        });
        return;
      }
      attempts += 1;
      if (attempts >= 12) {
        if (!wasOpen && menuBtn.getAttribute("aria-expanded") === "true") {
          try { menuBtn.click(); } catch (_) {}
        }
        finish();
        return;
      }
      requestAnimationFrame(poll);
    };
    requestAnimationFrame(poll);
  }

  function bindControlEvents(rootEl) {
    const group = rootEl ? rootEl.querySelector(".bot-theme-switch") : null;
    if (!group || group.__botThemeBound) return;
    group.__botThemeBound = true;
    group.addEventListener("click", (ev) => {
      const btn = ev.target?.closest?.(".bot-theme-opt[data-theme-target]");
      if (!btn) return;
      applyNativeTheme(btn.getAttribute("data-theme-target"), btn);
    });
    group.addEventListener("keydown", (ev) => {
      const k = ev.key;
      if (k !== "ArrowLeft" && k !== "ArrowRight" && k !== "Home" && k !== "End") return;
      const btns = Array.from(group.querySelectorAll(".bot-theme-opt[data-theme-target]"));
      if (btns.length < 2) return;
      ev.preventDefault();
      const target = k === "Home" ? "light" : k === "End" ? "dark" : (detectActiveTheme() === "dark" ? "light" : "dark");
      const targetBtn = btns.find((b) => b.getAttribute("data-theme-target") === target) || btns[0];
      applyNativeTheme(target, targetBtn);
    });
  }

  bindGlobalObserver();
  if (mode === "control") bindControlEvents(parentElement);
  syncThemeState();
  requestAnimationFrame(() => syncThemeState());
}
"""
