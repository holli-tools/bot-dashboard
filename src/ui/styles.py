"""Statisches Theme-CSS für eine moderne Desktop- & Smartphone-Darstellung."""

from __future__ import annotations

import streamlit as st

_STATIC_CSS = """
<style>
:root {
    --bot-bg: #0f172a;
    --bot-surface: #1e293b;
    --bot-text: #f8fafc;
    --bot-text-strong: #f1f5f9;
    --bot-text-body: #e2e8f0;
    --bot-text-soft: #cbd5e1;
    --bot-text-muted: #94a3b8;
    --bot-border: rgba(148, 163, 184, 0.22);
    --bot-border-subtle: rgba(148, 163, 184, 0.16);
    --bot-border-soft: rgba(148, 163, 184, 0.18);
    --bot-border-strong: rgba(148, 163, 184, 0.30);
    --bot-border-hover: rgba(148, 163, 184, 0.45);
    --bot-border-dashed: rgba(148, 163, 184, 0.26);
    --bot-border-row: rgba(148, 163, 184, 0.14);
    --bot-divider: rgba(148, 163, 184, 0.24);
    --bot-placeholder: rgba(148, 163, 184, 0.40);
    --bot-input-hint: rgba(148, 163, 184, 0.56);
    --bot-metric-bg: rgba(30, 41, 59, 0.65);
    --bot-card-bg: rgba(15, 23, 42, 0.58);
    --bot-card-bg-alt: rgba(15, 23, 42, 0.36);
    --bot-card-bg-deep: rgba(15, 23, 42, 0.62);
    --bot-card-bg-strong: rgba(15, 23, 42, 0.75);
    --bot-card-bg-pill: rgba(15, 23, 42, 0.68);
    --bot-launch-bg: linear-gradient(180deg, rgba(30, 41, 59, 0.72), rgba(15, 23, 42, 0.68));
    --bot-launch-hover: rgba(51, 65, 85, 0.76);
    --bot-launch-active: rgba(51, 65, 85, 0.92);
    --bot-surface-kpi: rgba(30, 41, 59, 0.55);
    --bot-surface-kpi-hover: rgba(51, 65, 85, 0.65);
    --bot-surface-nested: rgba(30, 41, 59, 0.35);
    --bot-surface-pill: rgba(30, 41, 59, 0.72);
    --bot-surface-pill-solid: rgba(30, 41, 59, 0.88);
    --bot-surface-th: rgba(30, 41, 59, 0.78);
    --bot-track-bg: rgba(51, 65, 85, 0.72);
    --bot-brand-shadow: 0 2px 10px rgba(56, 189, 248, 0.22);
    --bot-brand-sub: rgba(248, 250, 252, 0.65);
    --bot-nav-btn-bg: rgba(255, 255, 255, 0.04);
    --bot-nav-btn-border: rgba(255, 255, 255, 0.08);
    --bot-nav-btn-hover-bg: rgba(255, 255, 255, 0.09);
    --bot-nav-btn-hover-border: rgba(255, 255, 255, 0.20);
    --bot-nav-active-bg: rgba(59, 130, 246, 0.25);
    --bot-nav-active-border: #3b82f6;
    --bot-nav-active-shadow: 0 0 10px rgba(59, 130, 246, 0.25);
    --bot-nav-active-fg: #ffffff;
    --bot-switch-bg: rgba(15, 23, 42, 0.55);
    --bot-switch-border: rgba(148, 163, 184, 0.22);
    --bot-switch-fg: #94a3b8;
    --bot-switch-hover-fg: #f1f5f9;
    --bot-switch-active-bg: rgba(56, 189, 248, 0.18);
    --bot-switch-active-border: rgba(56, 189, 248, 0.50);
    --bot-switch-active-fg: #f8fafc;
    --bot-switch-active-shadow: 0 1px 4px rgba(0, 0, 0, 0.28);
    --bot-status-online-bg: rgba(34, 197, 94, 0.14);
    --bot-status-online-border: rgba(34, 197, 94, 0.38);
    --bot-status-online-fg: #dcfce7;
    --bot-status-asleep-bg: rgba(245, 158, 11, 0.15);
    --bot-status-asleep-border: rgba(245, 158, 11, 0.38);
    --bot-status-asleep-fg: #fef3c7;
    --bot-status-degraded-bg: rgba(234, 179, 8, 0.16);
    --bot-status-degraded-border: rgba(234, 179, 8, 0.42);
    --bot-status-degraded-fg: #fef9c3;
    --bot-status-offline-bg: rgba(239, 68, 68, 0.16);
    --bot-status-offline-border: rgba(239, 68, 68, 0.42);
    --bot-status-offline-fg: #fee2e2;
    --bot-paid-box-bg: linear-gradient(180deg, rgba(180, 83, 9, 0.16), rgba(15, 23, 42, 0.62));
    --bot-paid-box-border: rgba(245, 158, 11, 0.44);
    --bot-paid-pill-bg: rgba(245, 158, 11, 0.18);
    --bot-paid-pill-border: rgba(245, 158, 11, 0.50);
    --bot-paid-pill-fg: #fef3c7;
    --bot-custom-pill-fg: #fde68a;
    --bot-badge-bg: rgba(56, 189, 248, 0.14);
    --bot-badge-border: rgba(56, 189, 248, 0.38);
    --bot-badge-fg: #bae6fd;
    --bot-more-border: rgba(56, 189, 248, 0.42);
    --bot-more-hover: rgba(56, 189, 248, 0.24);
    --bot-merge-border: rgba(56, 189, 248, 0.34);
    --bot-accent: #7dd3fc;
    --bot-link: #60a5fa;
    --bot-backdrop-bg: rgba(15, 23, 42, 0.82);
    --bot-overlay-bg: rgba(15, 23, 42, 0.96);
    --bot-overlay-border: rgba(56, 189, 248, 0.45);
    --bot-overlay-shadow: 0 24px 64px rgba(0, 0, 0, 0.70);
    --bot-alert-trig-border: rgba(239, 68, 68, 0.85);
    --bot-alert-trig-bg: rgba(127, 29, 29, 0.28);
    --bot-alert-trig-shadow: 0 0 0 1px rgba(239, 68, 68, 0.2), 0 4px 14px rgba(127, 29, 29, 0.35);
    --bot-alert-trig-sum: rgba(185, 28, 28, 0.24);
    --bot-alert-trig-sum-hover: rgba(220, 38, 38, 0.34);
    --bot-tip-bg: #0f172a;
    --bot-tip-fg: #f8fafc;
    --bot-tip-shadow: 0 6px 20px rgba(0, 0, 0, 0.35);
    --bot-sk-tone-fb: #293548;
    --bot-sk-tone: color-mix(in oklab, #1e293b 86%, #f8fafc);
    --bot-sk-hi-fb: #3b4b63;
    --bot-sk-hi: color-mix(in oklab, #1e293b 70%, #f8fafc);
    --bot-sk-panel-bg: rgba(30, 41, 59, 0.45);
}

:root[data-bot-theme="light"] {
    --bot-bg: #f8fafc;
    --bot-surface: #ffffff;
    --bot-text: #0f172a;
    --bot-text-strong: #0f172a;
    --bot-text-body: #1e293b;
    --bot-text-soft: #334155;
    --bot-text-muted: #475569;
    --bot-border: rgba(15, 23, 42, 0.14);
    --bot-border-subtle: rgba(15, 23, 42, 0.10);
    --bot-border-soft: rgba(15, 23, 42, 0.12);
    --bot-border-strong: rgba(15, 23, 42, 0.22);
    --bot-border-hover: rgba(15, 23, 42, 0.32);
    --bot-border-dashed: rgba(15, 23, 42, 0.22);
    --bot-border-row: rgba(15, 23, 42, 0.10);
    --bot-divider: rgba(15, 23, 42, 0.14);
    --bot-placeholder: rgba(71, 85, 105, 0.58);
    --bot-input-hint: rgba(71, 85, 105, 0.72);
    --bot-metric-bg: #ffffff;
    --bot-card-bg: #ffffff;
    --bot-card-bg-alt: #f8fafc;
    --bot-card-bg-deep: #f8fafc;
    --bot-card-bg-strong: #f1f5f9;
    --bot-card-bg-pill: #f1f5f9;
    --bot-launch-bg: linear-gradient(180deg, #ffffff, #f8fafc);
    --bot-launch-hover: #f1f5f9;
    --bot-launch-active: #e2e8f0;
    --bot-surface-kpi: #ffffff;
    --bot-surface-kpi-hover: #f1f5f9;
    --bot-surface-nested: #f8fafc;
    --bot-surface-pill: #f1f5f9;
    --bot-surface-pill-solid: #e2e8f0;
    --bot-surface-th: #f1f5f9;
    --bot-track-bg: #e2e8f0;
    --bot-brand-shadow: 0 2px 10px rgba(2, 132, 199, 0.22);
    --bot-brand-sub: #475569;
    --bot-nav-btn-bg: rgba(255, 255, 255, 0.78);
    --bot-nav-btn-border: rgba(15, 23, 42, 0.12);
    --bot-nav-btn-hover-bg: #e2e8f0;
    --bot-nav-btn-hover-border: rgba(15, 23, 42, 0.24);
    --bot-nav-active-bg: rgba(2, 132, 199, 0.14);
    --bot-nav-active-border: #0284c7;
    --bot-nav-active-shadow: 0 1px 6px rgba(2, 132, 199, 0.20);
    --bot-nav-active-fg: #0c4a6e;
    --bot-switch-bg: rgba(15, 23, 42, 0.06);
    --bot-switch-border: rgba(15, 23, 42, 0.12);
    --bot-switch-fg: #475569;
    --bot-switch-hover-fg: #0f172a;
    --bot-switch-active-bg: #ffffff;
    --bot-switch-active-border: rgba(2, 132, 199, 0.45);
    --bot-switch-active-fg: #0f172a;
    --bot-switch-active-shadow: 0 1px 3px rgba(15, 23, 42, 0.12);
    --bot-status-online-bg: rgba(22, 163, 74, 0.12);
    --bot-status-online-border: rgba(22, 163, 74, 0.35);
    --bot-status-online-fg: #166534;
    --bot-status-asleep-bg: rgba(217, 119, 6, 0.12);
    --bot-status-asleep-border: rgba(217, 119, 6, 0.35);
    --bot-status-asleep-fg: #92400e;
    --bot-status-degraded-bg: rgba(202, 138, 4, 0.14);
    --bot-status-degraded-border: rgba(202, 138, 4, 0.40);
    --bot-status-degraded-fg: #854d0e;
    --bot-status-offline-bg: rgba(220, 38, 38, 0.12);
    --bot-status-offline-border: rgba(220, 38, 38, 0.36);
    --bot-status-offline-fg: #991b1b;
    --bot-paid-box-bg: linear-gradient(180deg, rgba(254, 243, 199, 0.65), #fffbeb);
    --bot-paid-box-border: rgba(217, 119, 6, 0.42);
    --bot-paid-pill-bg: rgba(217, 119, 6, 0.14);
    --bot-paid-pill-border: rgba(217, 119, 6, 0.42);
    --bot-paid-pill-fg: #92400e;
    --bot-custom-pill-fg: #92400e;
    --bot-badge-bg: rgba(2, 132, 199, 0.10);
    --bot-badge-border: rgba(2, 132, 199, 0.30);
    --bot-badge-fg: #0369a1;
    --bot-more-border: rgba(2, 132, 199, 0.38);
    --bot-more-hover: rgba(2, 132, 199, 0.18);
    --bot-merge-border: rgba(2, 132, 199, 0.30);
    --bot-accent: #0284c7;
    --bot-link: #0369a1;
    --bot-backdrop-bg: rgba(15, 23, 42, 0.42);
    --bot-overlay-bg: #ffffff;
    --bot-overlay-border: rgba(2, 132, 199, 0.40);
    --bot-overlay-shadow: 0 24px 64px rgba(15, 23, 42, 0.22);
    --bot-alert-trig-border: rgba(220, 38, 38, 0.72);
    --bot-alert-trig-bg: rgba(254, 226, 226, 0.55);
    --bot-alert-trig-shadow: 0 0 0 1px rgba(220, 38, 38, 0.15), 0 4px 12px rgba(220, 38, 38, 0.14);
    --bot-alert-trig-sum: rgba(254, 202, 202, 0.48);
    --bot-alert-trig-sum-hover: rgba(252, 165, 165, 0.55);
    --bot-tip-bg: #0f172a;
    --bot-tip-fg: #f8fafc;
    --bot-tip-shadow: 0 6px 20px rgba(15, 23, 42, 0.22);
    --bot-sk-tone-fb: #e2e8f0;
    --bot-sk-tone: color-mix(in oklab, #e2e8f0 84%, #ffffff);
    --bot-sk-hi-fb: #f1f5f9;
    --bot-sk-hi: color-mix(in oklab, #e2e8f0 45%, #ffffff);
    --bot-sk-panel-bg: #ffffff;
}

/* Silence Streamlit's native menu popover while switching themes programmatically */
html.bot-theme-menu-silenced [data-testid="stMainMenuPopover"] {
    opacity: 0 !important;
    visibility: hidden !important;
    pointer-events: none !important;
    transition: none !important;
}
html.bot-theme-menu-silenced section[data-testid="stSidebar"] button,
html.bot-theme-menu-silenced .bot-theme-opt {
    transition: none !important;
}

/* Sidebar branding */
.bot-brand-wrap {
    display: flex;
    align-items: center;
    gap: 12px;
    margin: 0.15rem 0 0.9rem 0;
}
.bot-brand-icon {
    border-radius: 9px;
    flex-shrink: 0;
    box-shadow: var(--bot-brand-shadow);
}
.bot-brand-body {
    min-width: 0;
}
.bot-brand-title {
    font-size: 1.45rem;
    font-weight: 700;
    color: var(--bot-text);
    line-height: 1.15;
    letter-spacing: -0.01em;
}
.bot-brand-sub {
    font-size: 0.82rem;
    color: var(--bot-brand-sub);
    margin-top: 2px;
}

/* Sidebar Light/Dark segmented switch */
.bot-theme-switch {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 4px;
    padding: 3px;
    width: 100%;
    border-radius: 10px;
    background: var(--bot-switch-bg);
    border: 1px solid var(--bot-switch-border);
    box-sizing: border-box;
}
.bot-theme-opt {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
    height: 34px;
    padding: 0 10px;
    border-radius: 7px;
    border: 1px solid transparent;
    background: transparent;
    color: var(--bot-switch-fg);
    font-size: 0.86rem;
    font-weight: 600;
    line-height: 1;
    cursor: pointer;
    transition: background 0.15s ease, color 0.15s ease, border-color 0.15s ease, box-shadow 0.15s ease;
}
.bot-theme-opt:hover {
    color: var(--bot-switch-hover-fg);
}
.bot-theme-opt[aria-checked="true"] {
    background: var(--bot-switch-active-bg);
    border-color: var(--bot-switch-active-border);
    color: var(--bot-switch-active-fg);
    box-shadow: var(--bot-switch-active-shadow);
}
.bot-theme-opt:focus-visible {
    outline: 2px solid var(--bot-accent);
    outline-offset: 1px;
}

.block-container,
[data-testid="stMainBlockContainer"] {
    padding-top: calc(3.75rem + 0.9rem) !important;
    padding-bottom: 3.5rem !important;
    max-width: 980px;
}

/* Muted input placeholders so empty examples never look like entered values */
[data-testid="stTextInput"] input::placeholder,
[data-testid="stTextArea"] textarea::placeholder,
[data-testid="stNumberInput"] input::placeholder,
[data-baseweb="input"] input::placeholder,
[data-baseweb="textarea"] textarea::placeholder,
[data-baseweb="select"] input::placeholder,
input::placeholder,
textarea::placeholder,
[data-testid="stTextInput"] input::-webkit-input-placeholder,
[data-testid="stTextArea"] textarea::-webkit-input-placeholder,
[data-testid="stNumberInput"] input::-webkit-input-placeholder,
[data-baseweb="input"] input::-webkit-input-placeholder,
[data-baseweb="textarea"] textarea::-webkit-input-placeholder,
[data-baseweb="select"] input::-webkit-input-placeholder,
input::-webkit-input-placeholder,
textarea::-webkit-input-placeholder,
[data-baseweb="select"] [class*="placeholder"] {
    color: var(--bot-placeholder) !important;
    opacity: 1 !important;
    font-weight: 400 !important;
}

/* Keep focus InputInstructions ("Press Enter to submit • 0/300") clear of placeholder text */
div[data-testid="stTextInput"] div[data-testid="InputInstructions"],
div[data-testid="stTextArea"] div[data-testid="InputInstructions"],
div[data-testid="stNumberInput"] div[data-testid="InputInstructions"] {
    position: absolute !important;
    top: 2px !important;
    bottom: auto !important;
    right: 2px !important;
    font-size: 0.70rem !important;
    line-height: 1.15 !important;
    color: var(--bot-input-hint) !important;
    background: transparent !important;
    pointer-events: none !important;
    z-index: 2 !important;
}
.block-container h1,
[data-testid="stMainBlockContainer"] h1 {
    margin-top: 0 !important;
    padding-top: 0.15rem !important;
    margin-bottom: 0.25rem !important;
    font-size: 1.95rem !important;
    line-height: 1.22 !important;
    overflow-wrap: break-word;
}
.block-container h2,
[data-testid="stMainBlockContainer"] h2 {
    margin-top: 0 !important;
    padding-top: 0.15rem !important;
    margin-bottom: 0.25rem !important;
    font-size: 1.55rem !important;
    line-height: 1.25 !important;
    overflow-wrap: break-word;
}
div[data-testid="stMetric"] {
    background: var(--bot-metric-bg);
    border: 1px solid var(--bot-border);
    border-radius: 9px !important;
    padding: 6px 10px !important;
    min-height: 0 !important;
}
div[data-testid="stMetric"] [data-testid="stMetricLabel"],
div[data-testid="stMetric"] [data-testid="stMetricLabel"] > div,
div[data-testid="stMetric"] [data-testid="stMetricLabel"] p {
    font-size: 0.72rem !important;
    line-height: 1.15 !important;
    white-space: normal !important;
    overflow: visible !important;
    text-overflow: clip !important;
    min-height: 0 !important;
}
div[data-testid="stMetric"] [data-testid="stMetricValue"],
div[data-testid="stMetric"] [data-testid="stMetricValue"] > div,
div[data-testid="stMetric"] [data-testid="stMetricValue"] * {
    font-size: 0.98rem !important;
    line-height: 1.22 !important;
    white-space: normal !important;
    overflow: visible !important;
    text-overflow: clip !important;
    overflow-wrap: anywhere !important;
}

/* Extra-kompakte AI-Brain Log- & Usage-KPI-Leiste */
.st-key-ai_logs_kpi_row div[data-testid="stMetric"],
.st-key-ai_usage_kpi_row div[data-testid="stMetric"] {
    padding: 5px 9px !important;
}
.st-key-ai_logs_kpi_row div[data-testid="stMetric"] [data-testid="stMetricValue"],
.st-key-ai_logs_kpi_row div[data-testid="stMetric"] [data-testid="stMetricValue"] > div,
.st-key-ai_usage_kpi_row div[data-testid="stMetric"] [data-testid="stMetricValue"],
.st-key-ai_usage_kpi_row div[data-testid="stMetric"] [data-testid="stMetricValue"] > div {
    font-size: 0.94rem !important;
}

/* Dashboard Top-Action-Buttons (Check All & Wake All) */
.st-key-overview_action_row div[data-testid="stButton"] > button {
    min-height: 38px !important;
    height: 38px !important;
    font-size: 0.88rem !important;
    padding: 0.3rem 0.6rem !important;
}

/* App-Karte: kompakter Launch-Button + nahtlos angedockter Expander ohne Lücken */
[class*="st-key-overview_app_card_"] {
    border: 1px solid var(--bot-border) !important;
    border-radius: 12px !important;
    background: var(--bot-card-bg) !important;
    overflow: hidden !important;
    margin-bottom: 0.15rem !important;
    padding: 0 !important;
    gap: 0 !important;
    row-gap: 0 !important;
}
[class*="st-key-overview_app_card_"] > div[data-testid="stVerticalBlock"] {
    gap: 0 !important;
    row-gap: 0 !important;
}
[class*="st-key-overview_app_card_"] div[data-testid="stExpander"] div[data-testid="stVerticalBlock"] {
    gap: 0.6rem !important;
    row-gap: 0.6rem !important;
}
[class*="st-key-overview_app_card_"] > div[data-testid="stElementContainer"],
[class*="st-key-overview_app_card_"] div[data-testid="stElementContainer"]:has(.app-launch-wrap),
[class*="st-key-overview_app_card_"] div[data-testid="stMarkdown"]:has(.app-launch-wrap),
[class*="st-key-overview_app_card_"] div[data-testid="stMarkdownContainer"]:has(.app-launch-wrap) {
    margin: 0 !important;
    padding: 0 !important;
    width: 100% !important;
}
.app-launch-wrap {
    margin: 0;
    padding: 0;
    width: 100%;
    display: block;
}
.app-launch-btn,
a.app-launch-btn,
a.app-launch-btn:link,
a.app-launch-btn:visited {
    display: flex !important;
    flex-direction: row !important;
    align-items: center !important;
    justify-content: space-between !important;
    gap: 0.7rem;
    width: 100%;
    min-height: 48px;
    padding: 0.56rem 0.9rem;
    text-decoration: none !important;
    color: var(--bot-text) !important;
    box-sizing: border-box;
    border-left: 4px solid #64748b;
    background: var(--bot-launch-bg);
    transition: background 0.15s ease, border-color 0.15s ease;
    cursor: pointer;
}
.app-launch-btn:hover,
a.app-launch-btn:hover {
    background: var(--bot-launch-hover);
    text-decoration: none !important;
    color: var(--bot-text) !important;
}
.app-launch-btn:active,
a.app-launch-btn:active {
    background: var(--bot-launch-active);
}
.app-launch-btn--online { border-left-color: #22c55e; }
.app-launch-btn--asleep { border-left-color: #f59e0b; }
.app-launch-btn--degraded { border-left-color: #eab308; }
.app-launch-btn--offline { border-left-color: #ef4444; }
.app-launch-btn--disabled { cursor: default; opacity: 0.8; }

.app-launch-main {
    display: inline-flex !important;
    align-items: center !important;
    gap: 0.55rem;
    flex-shrink: 0;
    min-width: 0;
}
.app-launch-title {
    font-size: 0.98rem;
    font-weight: 700;
    color: var(--bot-text);
    line-height: 1.2;
    white-space: nowrap;
}
.app-launch-status {
    display: inline-flex !important;
    align-items: center !important;
    font-size: 0.75rem;
    font-weight: 600;
    line-height: 1.2;
    padding: 0.14rem 0.52rem;
    border-radius: 999px;
    background: var(--bot-card-bg-strong);
    border: 1px solid var(--bot-border-strong);
    color: var(--bot-text-strong);
    white-space: nowrap;
}
.app-launch-status--online {
    background: var(--bot-status-online-bg);
    border-color: var(--bot-status-online-border);
    color: var(--bot-status-online-fg);
}
.app-launch-status--asleep {
    background: var(--bot-status-asleep-bg);
    border-color: var(--bot-status-asleep-border);
    color: var(--bot-status-asleep-fg);
}
.app-launch-status--degraded {
    background: var(--bot-status-degraded-bg);
    border-color: var(--bot-status-degraded-border);
    color: var(--bot-status-degraded-fg);
}
.app-launch-status--offline {
    background: var(--bot-status-offline-bg);
    border-color: var(--bot-status-offline-border);
    color: var(--bot-status-offline-fg);
}
.app-launch-meta {
    display: inline-flex !important;
    align-items: center !important;
    justify-content: flex-end !important;
    gap: 0.48rem;
    flex: 1 1 auto;
    min-width: 0;
}
.app-launch-facts {
    display: inline-flex !important;
    flex-direction: row !important;
    flex-wrap: wrap !important;
    align-items: center !important;
    justify-content: flex-end !important;
    gap: 0.32rem;
}
.app-fact-pill {
    display: inline-flex !important;
    align-items: center !important;
    width: auto !important;
    flex: 0 0 auto !important;
    font-size: 0.73rem;
    font-weight: 500;
    line-height: 1.2;
    padding: 0.14rem 0.46rem;
    border-radius: 999px;
    background: var(--bot-card-bg-pill);
    border: 1px solid var(--bot-border);
    color: var(--bot-text-soft);
    white-space: nowrap;
}
.app-launch-ext {
    display: inline-flex !important;
    align-items: center !important;
    font-size: 0.95rem;
    color: var(--bot-text-muted);
    line-height: 1;
    flex-shrink: 0;
    transition: transform 0.15s ease, color 0.15s ease;
}
.app-launch-btn:hover .app-launch-ext {
    color: var(--bot-text);
    transform: translate(2px, -2px);
}

/* Angedockter Expander unter dem App-Launch-Button */
[class*="st-key-overview_app_card_"] div[data-testid="stExpander"] {
    border: none !important;
    border-top: 1px solid var(--bot-border-subtle) !important;
    border-radius: 0 !important;
    background: var(--bot-card-bg-alt) !important;
    margin: 0 !important;
}
[class*="st-key-overview_app_card_"] div[data-testid="stExpander"] details {
    border: none !important;
    border-radius: 0 !important;
}
[class*="st-key-overview_app_card_"] div[data-testid="stExpander"] summary {
    padding: 0.36rem 0.9rem !important;
    min-height: 32px !important;
    font-size: 0.80rem !important;
    color: var(--bot-text-muted) !important;
}
[class*="st-key-overview_app_card_"] div[data-testid="stExpander"] details[open] > div {
    padding: 0.45rem 0.95rem 0.9rem 0.95rem !important;
}

/* Einheitliche Button-, Link- & Selectbox-Höhe für saubere horizontale Linien */
div[data-testid="stButton"] > button,
div[data-testid="stLinkButton"] > a {
    min-height: 40px !important;
    height: 40px !important;
    display: inline-flex !important;
    align-items: center !important;
    justify-content: center !important;
    font-size: 0.90rem !important;
    font-weight: 500 !important;
    padding: 0.4rem 0.6rem !important;
    border-radius: 8px !important;
    box-sizing: border-box !important;
    width: 100% !important;
    text-decoration: none !important;
    white-space: nowrap !important;
}
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    min-height: 40px !important;
}

/* Gut lesbare, unbeschnittene Feedback-Banner & wegklickbare Alerts */
div[data-testid="stAlert"] { margin-bottom: 0.35rem !important; }
div[data-testid="stAlert"] > div {
    padding: 0.72rem 1rem !important;
    border-radius: 10px !important;
    min-height: 42px !important;
    height: auto !important;
    overflow: visible !important;
}
div[data-testid="stAlert"] [data-testid="stMarkdownContainer"],
div[data-testid="stAlert"] [data-testid="stCaptionContainer"] {
    margin-bottom: 0 !important;
}
div[data-testid="stAlert"] p {
    margin: 0 0 0.28rem 0 !important;
    font-size: 0.94rem !important;
    line-height: 1.44 !important;
}
div[data-testid="stAlert"] p:last-child,
div[data-testid="stAlert"] ul:last-child {
    margin-bottom: 0 !important;
}
div[data-testid="stAlert"] ul {
    margin: 0.25rem 0 0 0 !important;
    padding-left: 1.2rem !important;
}
div[data-testid="stAlert"] li {
    margin: 0.16rem 0 !important;
    font-size: 0.91rem !important;
    line-height: 1.42 !important;
}
div[data-testid="stSpinner"] { margin: 0.35rem 0 0.25rem 0 !important; }

[class*="st-key-dismissible_alert_"] div[data-testid="stHorizontalBlock"] {
    display: flex !important;
    flex-direction: row !important;
    flex-wrap: nowrap !important;
    align-items: flex-start !important;
    gap: 0.4rem !important;
}
[class*="st-key-dismissible_alert_"] :is([data-testid="stColumn"], [data-testid="column"]):first-child {
    flex: 1 1 auto !important;
    min-width: 0 !important;
    width: auto !important;
}
[class*="st-key-dismissible_alert_"] :is([data-testid="stColumn"], [data-testid="column"]):last-child {
    flex: 0 0 38px !important;
    min-width: 38px !important;
    width: 38px !important;
}
[class*="st-key-dismissible_alert_"] div[data-testid="stAlert"] {
    margin-bottom: 0 !important;
}
[class*="st-key-dismissible_alert_"] div[data-testid="stButton"] > button {
    min-height: 38px !important;
    height: 38px !important;
    padding: 0 !important;
    font-size: 0.88rem !important;
    border-radius: 8px !important;
    opacity: 0.85;
}
[class*="st-key-dismissible_alert_"] div[data-testid="stButton"] > button:hover {
    opacity: 1;
}

/* Kompakte Vault-Key-Zeilen (sauber ohne negatives Markdown-Margin-Overlap) */
[class*="st-key-ai_vault_list_"] > div[data-testid="stVerticalBlock"] {
    gap: 0.48rem !important;
    row-gap: 0.48rem !important;
}
[class*="st-key-ai_vault_list_"] :is([data-testid="stColumn"], [data-testid="column"]) > div[data-testid="stVerticalBlock"] {
    gap: 0.2rem !important;
    row-gap: 0.2rem !important;
}
[class*="st-key-ai_vault_list_"] [data-testid="stMarkdownContainer"],
[class*="st-key-ai_vault_list_"] [data-testid="stCaptionContainer"] {
    margin-bottom: 0 !important;
}
[class*="st-key-ai_vault_list_"] p {
    margin: 0 !important;
    line-height: 1.35 !important;
}
[class*="st-key-ai_vault_list_"] code {
    padding: 0 !important;
    margin: 0 !important;
    background: transparent !important;
    border: none !important;
    border-radius: 0 !important;
}
[class*="st-key-ai_vault_list_"] div[data-testid="stButton"] > button {
    min-height: 36px !important;
    height: 36px !important;
    padding: 0.22rem 0.5rem !important;
    font-size: 0.84rem !important;
}

/* Kompakte Border-Cards */
div[data-testid="stVerticalBlockBorderWrapper"] { border-radius: 12px; }
div[data-testid="stVerticalBlockBorderWrapper"] > div { padding: 0.9rem 1.1rem !important; }
div[data-testid="stVerticalBlockBorderWrapper"] ul { margin: 0.35rem 0 !important; padding-left: 1.15rem !important; }
div[data-testid="stVerticalBlockBorderWrapper"] li { margin: 0.2rem 0 !important; line-height: 1.45 !important; font-size: 0.92rem !important; }

/* Sidebar Navigation */
section[data-testid="stSidebar"] hr {
    margin: 0.85rem 0 !important;
    border-color: var(--bot-divider) !important;
}
section[data-testid="stSidebar"] :is([class*="st-key-nav_page_"], [class*="st-key-nav_logout_btn"]) div[data-testid="stButton"] > button {
    min-height: 48px !important;
    height: 48px !important;
    padding: 10px 16px !important;
    margin-bottom: 4px !important;
    border-radius: 10px !important;
    justify-content: flex-start !important;
    align-items: center !important;
    text-align: left !important;
    font-size: 1.02rem !important;
    font-weight: 500 !important;
    transition: all 0.15s ease-in-out !important;
}
section[data-testid="stSidebar"] :is([class*="st-key-nav_page_"], [class*="st-key-nav_logout_btn"]) div[data-testid="stButton"] > button > div,
section[data-testid="stSidebar"] :is([class*="st-key-nav_page_"], [class*="st-key-nav_logout_btn"]) div[data-testid="stButton"] > button > div > div {
    display: flex !important;
    align-items: center !important;
    justify-content: flex-start !important;
    width: 100% !important;
    gap: 12px !important;
}
section[data-testid="stSidebar"] :is([class*="st-key-nav_page_"], [class*="st-key-nav_logout_btn"]) div[data-testid="stButton"] > button :is([data-testid="stIconEmoji"], [data-testid="stIconMaterial"]) {
    width: 24px !important;
    min-width: 24px !important;
    height: 24px !important;
    display: inline-flex !important;
    align-items: center !important;
    justify-content: center !important;
    font-size: 1.15rem !important;
    line-height: 1 !important;
    flex-shrink: 0 !important;
    margin: 0 !important;
}
section[data-testid="stSidebar"] :is([class*="st-key-nav_page_"], [class*="st-key-nav_logout_btn"]) div[data-testid="stButton"] > button p {
    font-size: 1.02rem !important;
    font-weight: 500 !important;
    line-height: 1.35 !important;
    margin: 0 !important;
}
section[data-testid="stSidebar"] :is([class*="st-key-nav_page_"], [class*="st-key-nav_logout_btn"]) div[data-testid="stButton"] > button[kind="secondary"] {
    background: var(--bot-nav-btn-bg) !important;
    border: 1px solid var(--bot-nav-btn-border) !important;
    color: var(--bot-text-body) !important;
}
section[data-testid="stSidebar"] :is([class*="st-key-nav_page_"], [class*="st-key-nav_logout_btn"]) div[data-testid="stButton"] > button[kind="secondary"]:hover {
    background: var(--bot-nav-btn-hover-bg) !important;
    border-color: var(--bot-nav-btn-hover-border) !important;
}
section[data-testid="stSidebar"] [class*="st-key-nav_page_"] div[data-testid="stButton"] > button[kind="primary"] {
    background: var(--bot-nav-active-bg) !important;
    border: 1px solid var(--bot-nav-active-border) !important;
    box-shadow: var(--bot-nav-active-shadow) !important;
    color: var(--bot-nav-active-fg) !important;
}
section[data-testid="stSidebar"] [class*="st-key-nav_page_"] div[data-testid="stButton"] > button[kind="primary"] p {
    color: var(--bot-nav-active-fg) !important;
}

@media (max-width: 768px) {
    .block-container,
    [data-testid="stMainBlockContainer"] {
        padding-top: calc(3.75rem + env(safe-area-inset-top, 0px) + 1rem) !important;
        padding-bottom: 4.25rem !important;
        padding-left: 0.75rem !important;
        padding-right: 0.75rem !important;
    }
    .block-container h1,
    [data-testid="stMainBlockContainer"] h1 {
        font-size: 1.5rem !important;
        line-height: 1.22 !important;
    }
    .block-container h2,
    [data-testid="stMainBlockContainer"] h2 {
        font-size: 1.32rem !important;
        line-height: 1.25 !important;
    }
    /* Check All / Wake All bleiben mobil nebeneinander */
    .st-key-overview_action_row div[data-testid="stHorizontalBlock"] {
        display: flex !important;
        flex-direction: row !important;
        flex-wrap: nowrap !important;
        gap: 0.45rem !important;
    }
    .st-key-overview_action_row :is([data-testid="stColumn"], [data-testid="column"]) {
        width: auto !important;
        min-width: 0 !important;
        max-width: none !important;
        flex: 1 1 0 !important;
        flex-basis: 0 !important;
    }
    .st-key-ai_logs_kpi_row div[data-testid="stMetric"],
    .st-key-ai_usage_kpi_row div[data-testid="stMetric"] {
        padding: 4px 7px !important;
        border-radius: 8px !important;
    }
    .st-key-ai_logs_kpi_row div[data-testid="stMetric"] [data-testid="stMetricLabel"] p,
    .st-key-ai_usage_kpi_row div[data-testid="stMetric"] [data-testid="stMetricLabel"] p {
        font-size: 0.66rem !important;
        white-space: normal !important;
        overflow: visible !important;
        text-overflow: clip !important;
    }
    .st-key-ai_logs_kpi_row div[data-testid="stMetric"] [data-testid="stMetricValue"],
    .st-key-ai_logs_kpi_row div[data-testid="stMetric"] [data-testid="stMetricValue"] > div,
    .st-key-ai_usage_kpi_row div[data-testid="stMetric"] [data-testid="stMetricValue"],
    .st-key-ai_usage_kpi_row div[data-testid="stMetric"] [data-testid="stMetricValue"] > div {
        font-size: 0.88rem !important;
    }
    .st-key-overview_action_row div[data-testid="stButton"] > button {
        min-height: 38px !important;
        height: 38px !important;
        font-size: 0.84rem !important;
        padding: 0.25rem 0.45rem !important;
    }
    /* Mobile App-Button: kompakt 2-zeilig mit kleinen Pills nebeneinander */
    .app-launch-btn,
    a.app-launch-btn,
    a.app-launch-btn:link,
    a.app-launch-btn:visited {
        flex-direction: column !important;
        align-items: stretch !important;
        gap: 0.38rem;
        padding: 0.58rem 0.78rem;
    }
    .app-launch-main {
        display: flex !important;
        width: 100% !important;
        justify-content: space-between !important;
        align-items: center !important;
    }
    .app-launch-title {
        font-size: 0.95rem;
    }
    .app-launch-status {
        font-size: 0.72rem;
        padding: 0.12rem 0.46rem;
    }
    .app-launch-meta {
        display: flex !important;
        width: 100% !important;
        justify-content: space-between !important;
        align-items: center !important;
        gap: 0.35rem;
    }
    .app-launch-facts {
        justify-content: flex-start !important;
        gap: 0.26rem;
    }
    .app-fact-pill {
        font-size: 0.69rem;
        padding: 0.12rem 0.40rem;
    }
    section[data-testid="stSidebar"] :is([class*="st-key-nav_page_"], [class*="st-key-nav_logout_btn"]) div[data-testid="stButton"] > button {
        min-height: 52px !important;
        height: 52px !important;
        padding: 12px 16px !important;
        margin-bottom: 8px !important;
    }
    /* AI-Brain Tabs: sauber horizontal scrollbar auf schmalen Smartphones */
    div[data-testid="stTabs"] [role="tablist"] {
        overflow-x: auto !important;
        overflow-y: hidden !important;
        flex-wrap: nowrap !important;
        scrollbar-width: none !important;
        -webkit-overflow-scrolling: touch;
        gap: 0.25rem !important;
    }
    div[data-testid="stTabs"] [role="tablist"]::-webkit-scrollbar { display: none; }
    div[data-testid="stTabs"] [role="tab"] {
        flex: 0 0 auto !important;
        white-space: nowrap !important;
        padding: 0.38rem 0.56rem !important;
        font-size: 0.80rem !important;
    }
    /* AI-Brain Mobile 2x2 Grid für Ablauf-Schritte, Log- & Usage-KPIs */
    .st-key-ai_opt_steps_row div[data-testid="stHorizontalBlock"],
    .st-key-ai_logs_kpi_row div[data-testid="stHorizontalBlock"],
    .st-key-ai_usage_kpi_row div[data-testid="stHorizontalBlock"] {
        display: grid !important;
        grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
        gap: 0.45rem !important;
    }
    .st-key-ai_opt_steps_row :is([data-testid="stColumn"], [data-testid="column"]),
    .st-key-ai_logs_kpi_row :is([data-testid="stColumn"], [data-testid="column"]),
    .st-key-ai_usage_kpi_row :is([data-testid="stColumn"], [data-testid="column"]) {
        width: auto !important;
        min-width: 0 !important;
        max-width: none !important;
    }
    /* AI-Brain Mobile kompakte Button-Zeilen (Testen / Toggle / Entfernen) */
    .st-key-ai_model_actions div[data-testid="stHorizontalBlock"],
    .st-key-ai_tool_actions div[data-testid="stHorizontalBlock"],
    .st-key-ai_logs_actions div[data-testid="stHorizontalBlock"] {
        display: flex !important;
        flex-direction: row !important;
        flex-wrap: nowrap !important;
        gap: 0.4rem !important;
    }
    .st-key-ai_model_actions :is([data-testid="stColumn"], [data-testid="column"]),
    .st-key-ai_tool_actions :is([data-testid="stColumn"], [data-testid="column"]),
    .st-key-ai_logs_actions :is([data-testid="stColumn"], [data-testid="column"]) {
        width: auto !important;
        min-width: 0 !important;
        max-width: none !important;
        flex: 1 1 0 !important;
    }
    .st-key-ai_model_actions div[data-testid="stButton"] > button,
    .st-key-ai_tool_actions div[data-testid="stButton"] > button,
    .st-key-ai_logs_actions div[data-testid="stButton"] > button {
        font-size: 0.80rem !important;
        padding: 0.25rem 0.35rem !important;
        min-height: 36px !important;
        height: 36px !important;
    }
    .ai-seq-grid {
        grid-template-columns: 1fr !important;
    }
    [class*="st-key-ai_vault_list_"] div[data-testid="stHorizontalBlock"] {
        display: flex !important;
        flex-direction: row !important;
        flex-wrap: nowrap !important;
        align-items: center !important;
        gap: 0.45rem !important;
    }
    [class*="st-key-ai_vault_list_"] :is([data-testid="stColumn"], [data-testid="column"]):first-child {
        flex: 1 1 auto !important;
        min-width: 0 !important;
        width: auto !important;
    }
    [class*="st-key-ai_vault_list_"] :is([data-testid="stColumn"], [data-testid="column"]):last-child {
        flex: 0 0 128px !important;
        min-width: 118px !important;
        width: 128px !important;
    }
    [class*="st-key-ai_vault_list_"] div[data-testid="stButton"] > button {
        font-size: 0.78rem !important;
        padding: 0.2rem 0.35rem !important;
        min-height: 36px !important;
        height: 36px !important;
    }
}

/* AI-Brain Sequencing Cards (Desktop 2-Spalten, Mobile 1-Spalte) */
.ai-seq-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 0.65rem;
    margin: 0.35rem 0 0.45rem 0;
}
.ai-seq-box {
    background: var(--bot-card-bg);
    border: 1px solid var(--bot-border);
    border-radius: 10px;
    padding: 0.62rem 0.78rem;
}
.ai-seq-box--paid {
    border-color: var(--bot-paid-box-border);
    background: var(--bot-paid-box-bg);
}
.ai-seq-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.4rem;
    margin-bottom: 0.42rem;
    font-size: 0.82rem;
    font-weight: 700;
    color: var(--bot-text-strong);
}
.ai-seq-pills {
    display: flex;
    flex-wrap: wrap;
    gap: 0.28rem;
    margin: 0.22rem 0 0.38rem 0;
}
.ai-seq-pill {
    display: inline-flex;
    align-items: center;
    font-size: 0.72rem;
    font-weight: 500;
    padding: 0.14rem 0.46rem;
    border-radius: 999px;
    background: var(--bot-surface-pill-solid);
    border: 1px solid var(--bot-border);
    color: var(--bot-text-body);
    white-space: nowrap;
}
.ai-seq-pill--primary {
    background: var(--bot-status-online-bg);
    border-color: var(--bot-status-online-border);
    color: var(--bot-status-online-fg);
    font-weight: 600;
}
.ai-seq-pill--paid {
    background: var(--bot-paid-pill-bg);
    border-color: var(--bot-paid-pill-border);
    color: var(--bot-paid-pill-fg);
    font-weight: 600;
}
.ai-seq-meta {
    font-size: 0.74rem;
    color: var(--bot-text-muted);
    line-height: 1.38;
}
.ai-seq-merge-bar {
    margin: 0.25rem 0 0.45rem 0;
    padding: 0.45rem 0.72rem;
    border-radius: 9px;
    border: 1px solid var(--bot-merge-border);
    background: var(--bot-card-bg-deep);
    font-size: 0.76rem;
    color: var(--bot-text-soft);
    line-height: 1.42;
    overflow-wrap: anywhere;
}
.ai-task-card {
    margin: 0.45rem 0 0.35rem 0;
    padding: 0.65rem 0.8rem;
    border-radius: 12px;
    border: 1px solid var(--bot-border);
    background: var(--bot-card-bg-alt);
    overflow-wrap: anywhere;
}
.ai-task-head {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 0.4rem;
    margin-bottom: 0.28rem;
    font-size: 0.88rem;
    font-weight: 700;
    color: var(--bot-text);
}
.ai-task-badges {
    display: flex;
    flex-wrap: wrap;
    gap: 0.25rem;
}
.ai-seq-pill--badge {
    background: var(--bot-badge-bg);
    border-color: var(--bot-badge-border);
    color: var(--bot-badge-fg);
    font-weight: 600;
}
.ai-seq-pill--custom {
    background: var(--bot-paid-pill-bg);
    border-color: var(--bot-paid-pill-border);
    color: var(--bot-custom-pill-fg);
    font-weight: 700;
}
details.ai-seq-more {
    display: inline-block;
    max-width: 100%;
}
details.ai-seq-more > summary {
    list-style: none;
    cursor: pointer;
    user-select: none;
}
details.ai-seq-more > summary::-webkit-details-marker,
details.ai-seq-inline > summary::-webkit-details-marker {
    display: none;
}
details.ai-seq-more > summary.ai-seq-pill--more {
    background: var(--bot-badge-bg);
    border-color: var(--bot-more-border);
    color: var(--bot-badge-fg);
    font-weight: 600;
}
details.ai-seq-more > summary.ai-seq-pill--more:hover {
    background: var(--bot-more-hover);
}
details.ai-seq-more[open] {
    display: block;
    width: 100%;
    margin-top: 0.22rem;
}
.ai-seq-more-list {
    display: flex;
    flex-wrap: wrap;
    gap: 0.26rem;
    margin-top: 0.3rem;
    padding-top: 0.3rem;
    border-top: 1px dashed var(--bot-border-dashed);
}
details.ai-seq-inline {
    display: inline;
}
details.ai-seq-inline > summary {
    display: inline-block;
    list-style: none;
    cursor: pointer;
    color: var(--bot-accent);
    font-weight: 600;
    margin-left: 0.28rem;
}
details.ai-seq-inline[open] > span {
    display: inline;
    color: var(--bot-text-soft);
}

/* Turso DB Pool-Quota-Balken */
.turso-quota-wrap {
    margin: 0.35rem 0 0.5rem 0;
    padding: 0.55rem 0.78rem;
    border-radius: 10px;
    background: var(--bot-card-bg);
    border: 1px solid var(--bot-border);
    font-variant-numeric: tabular-nums;
}
.turso-quota-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.5rem;
    margin-bottom: 0.38rem;
    font-size: 0.84rem;
    line-height: 1.3;
}
.turso-quota-label {
    font-weight: 600;
    color: var(--bot-text-body);
}
.turso-quota-value {
    font-weight: 500;
    color: var(--bot-text-muted);
}
.turso-quota-track {
    width: 100%;
    height: 7px;
    border-radius: 999px;
    background: var(--bot-track-bg);
    overflow: hidden;
}
.turso-quota-fill {
    height: 100%;
    border-radius: 999px;
    transition: width 200ms cubic-bezier(0.22, 1, 0.36, 1);
}
.turso-quota-fill--ok {
    background: linear-gradient(90deg, #22c55e, #38bdf8);
}
.turso-quota-fill--warning {
    background: linear-gradient(90deg, #f59e0b, #eab308);
}
.turso-quota-fill--critical {
    background: linear-gradient(90deg, #ef4444, #f97316);
}
@media (prefers-reduced-motion: reduce) {
    .turso-quota-fill {
        transition: none;
    }
}

/* Horizontal scrollbare Markdown-Tabellen (z. B. Turso DB) */
div[data-testid="stTable"],
div[data-testid="stTable"] > div { overflow-x: auto !important; max-width: 100% !important; }

/* Unsichtbare Auth-Storage-Bridge & Overlay-Container ohne Layout-Abstand */
div[data-testid="stElementContainer"]:has(.bot-dash-auth-bridge),
div[data-testid="stElementContainer"]:has(.bot-dash-nav-bridge),
div[data-testid="stElementContainer"]:has(.bot-dash-theme-sync),
div[data-testid="stElementContainer"]:has(.bot-page-marker),
[data-testid="stMainBlockContainer"] > div > div[data-testid="stElementContainer"]:first-child:has(style) {
    display: none !important; margin: 0 !important; padding: 0 !important; height: 0 !important;
}
@keyframes botDashLoginReveal {
    0%, 82% { opacity: 0; visibility: hidden; pointer-events: none; }
    100% { opacity: 1; visibility: visible; pointer-events: auto; }
}
.st-key-auth_login_gate {
    animation: botDashLoginReveal 0.65s ease-out forwards;
}
html.bot-dash-login-ready:not(.bot-dash-autologin-pending) .st-key-auth_login_gate {
    animation: none !important;
    opacity: 1 !important;
    visibility: visible !important;
    pointer-events: auto !important;
}
/* Login-Box während Auto-Login/Rerun niemals abgeschwächt (stale) anzeigen */
.st-key-auth_login_gate[data-stale="true"],
.st-key-auth_login_gate:has([data-stale="true"]),
[data-stale="true"]:has(.st-key-auth_login_gate),
[data-stale="true"] .st-key-auth_login_gate,
body:has([data-testid="stSpinner"]) .st-key-auth_login_gate,
html.bot-dash-autologin-pending .st-key-auth_login_gate {
    display: none !important;
    visibility: hidden !important;
    opacity: 0 !important;
    height: 0 !important;
    margin: 0 !important;
    padding: 0 !important;
    overflow: hidden !important;
}
div[data-testid="stElementContainer"]:has(:is(.ai-task-backdrop, #ai-brain-instant-backdrop)) {
    height: 0 !important; margin: 0 !important; padding: 0 !important; overflow: visible !important;
}

/* Task-Overlay: blockierter Hintergrund (Body-Portal) + lesbare Fortschritts-Box im Vordergrund */
html.ai-task-locking,
html.ai-task-locking body {
    overflow: hidden !important;
}
.ai-task-backdrop,
#ai-brain-global-backdrop.active {
    position: fixed; inset: 0; width: 100vw; height: 100vh;
    background-color: var(--bot-backdrop-bg);
    backdrop-filter: blur(6px); -webkit-backdrop-filter: blur(6px);
    pointer-events: all; cursor: wait;
}
.ai-task-backdrop { z-index: 999990; }
#ai-brain-global-backdrop {
    display: none; z-index: 999990; align-items: center; justify-content: center;
}
#ai-brain-global-backdrop.active { display: flex !important; }
#ai-brain-global-backdrop.priming { pointer-events: none !important; }
body:has(#ai-brain-global-backdrop.active) .ai-task-backdrop { display: none !important; }
body:has(.st-key-ai_task_overlay) #ai-brain-global-backdrop .ai-instant-card { display: none !important; }
.ai-instant-card {
    width: min(500px, 90vw); background: var(--bot-overlay-bg); color: var(--bot-text-body);
    border: 1px solid var(--bot-overlay-border); border-radius: 14px; padding: 1.1rem 1.35rem;
    box-shadow: var(--bot-overlay-shadow);
}
.ai-instant-sub {
    font-size: 0.9rem;
    color: var(--bot-text-muted);
    margin-top: 0.35rem;
}
.st-key-ai_task_overlay {
    position: fixed !important; top: 50% !important; left: 50% !important;
    transform: translate(-50%, -50%) !important; width: min(560px, 92vw) !important; z-index: 1000001 !important;
    background: var(--bot-overlay-bg) !important; border: 1px solid var(--bot-overlay-border) !important;
    border-radius: 14px !important; padding: 1.15rem 1.35rem !important;
    box-shadow: var(--bot-overlay-shadow) !important; pointer-events: all !important;
}
/* Alert-Bot compact 4-card KPI bar (fits cleanly on phones in one row) */
.ab-kpi-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 8px;
    max-width: 420px;
    width: 100%;
    margin: 0.15rem 0 0.4rem 0;
}
.ab-kpi-single {
    display: inline-flex;
    align-items: center;
    margin: 0;
    line-height: 1;
}
.ab-kpi-single .ab-kpi-card {
    height: 40px;
    min-height: 40px;
    box-sizing: border-box;
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 0 14px;
    border-radius: 8px;
    background: var(--bot-surface-kpi);
    border: 1px solid var(--bot-border);
    white-space: nowrap;
}
.ab-kpi-dot {
    width: 8px;
    height: 8px;
    border-radius: 999px;
    flex-shrink: 0;
}
.ab-kpi-dot-on {
    background: #22c55e;
    box-shadow: 0 0 8px rgba(34, 197, 94, 0.55);
}
.ab-kpi-dot-off {
    background: #64748b;
}
.ab-kpi-single .ab-kpi-label {
    font-size: 0.86rem;
    font-weight: 500;
    color: var(--bot-text-soft);
    text-transform: none;
    letter-spacing: 0;
    line-height: 1;
}
.ab-kpi-pill {
    font-size: 0.84rem;
    font-weight: 700;
    color: var(--bot-status-online-fg);
    background: var(--bot-status-online-bg);
    border: 1px solid var(--bot-status-online-border);
    border-radius: 999px;
    padding: 2px 8px;
    line-height: 1.15;
}
.ab-rule-desc {
    font-size: 0.9rem;
    margin: 2px 0 6px 0;
    color: var(--bot-text-body);
}
.ab-rule-meta {
    font-size: 0.8rem;
    color: var(--bot-text-muted);
    margin-bottom: 8px;
}
.ab-rule-link {
    color: var(--bot-link);
}
[class*="st-key-alerts_top_toolbar"] {
    margin: 0.15rem 0 0.55rem 0 !important;
    gap: 0.6rem !important;
    align-items: center !important;
}
[class*="st-key-alerts_top_toolbar"] div[data-testid="stElementContainer"],
[class*="st-key-alerts_top_toolbar"] div[data-testid="stMarkdown"],
[class*="st-key-alerts_top_toolbar"] div[data-testid="stMarkdownContainer"],
[class*="st-key-alerts_top_toolbar"] div[data-testid="stMarkdownContainer"] p,
[class*="st-key-alerts_top_toolbar"] div[data-testid="stPopover"] {
    margin: 0 !important;
    padding: 0 !important;
    line-height: 1 !important;
    display: flex !important;
    align-items: center !important;
}
[class*="st-key-alerts_top_toolbar"] button[data-testid="stPopoverButton"] {
    height: 40px !important;
    min-height: 40px !important;
    border-radius: 8px !important;
    border: 1px solid var(--bot-border) !important;
    background: var(--bot-surface-kpi) !important;
    padding: 0 14px !important;
    margin: 0 !important;
    box-sizing: border-box !important;
    transition: border-color 0.15s ease, background 0.15s ease !important;
}
[class*="st-key-alerts_top_toolbar"] button[data-testid="stPopoverButton"]:hover {
    border-color: var(--bot-border-hover) !important;
    background: var(--bot-surface-kpi-hover) !important;
}
div[data-testid="stPopoverBody"] div[data-testid="stForm"] div[data-testid="stElementContainer"]:has([data-testid="stCheckbox"]) {
    width: 100% !important;
    max-width: 100% !important;
    align-self: stretch !important;
}
div[data-testid="stPopoverBody"] div[data-testid="stForm"] div[data-testid="stCheckbox"] {
    width: 100% !important;
    display: flex !important;
    align-items: center !important;
}
div[data-testid="stPopoverBody"] div[data-testid="stForm"] div[data-testid="stCheckbox"] > label {
    width: 100% !important;
    flex: 1 1 auto !important;
    display: flex !important;
    align-items: center !important;
}
div[data-testid="stPopoverBody"] div[data-testid="stForm"] div[data-testid="stCheckbox"] > label > div:last-of-type {
    flex: 1 1 auto !important;
    min-width: 0 !important;
}
div[data-testid="stPopoverBody"] div[data-testid="stForm"] div[data-testid="stCheckbox"] [data-testid="stWidgetLabel"] {
    width: 100% !important;
    flex: 1 1 auto !important;
    display: flex !important;
    align-items: center !important;
    justify-content: space-between !important;
}
div[data-testid="stPopoverBody"] div[data-testid="stForm"] div[data-testid="stCheckbox"] [data-testid="stWidgetLabel"] > span:last-child {
    margin-left: auto !important;
    padding-left: 0.5rem !important;
    flex-shrink: 0 !important;
    display: flex !important;
    align-items: center !important;
}
div[data-testid="stPopoverBody"] div[data-testid="stForm"] div[data-testid="stCheckbox"] [data-testid="stTooltipIcon"] {
    margin-left: 0 !important;
    flex-shrink: 0 !important;
}
.ab-kpi-card {
    background: var(--bot-surface-kpi);
    border: 1px solid var(--bot-border-soft);
    border-radius: 8px;
    padding: 5px 6px;
    text-align: center;
    min-width: 0;
}
.ab-kpi-label {
    font-size: 0.72rem;
    font-weight: 500;
    color: var(--bot-text-muted);
    line-height: 1.15;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}
.ab-kpi-value {
    font-size: 1.1rem;
    font-weight: 600;
    color: var(--bot-text);
    line-height: 1.25;
    margin-top: 1px;
    font-variant-numeric: tabular-nums;
}
@media (max-width: 480px) {
    .ab-kpi-grid { gap: 5px; }
    .ab-kpi-card { padding: 4px 3px; border-radius: 6px; }
    .ab-kpi-label { font-size: 0.65rem; }
    .ab-kpi-value { font-size: 1rem; }
}
/* Triggered alert expander highlight (clears automatically on next non-triggered check) */
[class*="st-key-alert_card_triggered_"] div[data-testid="stExpander"] {
    border: 1.5px solid var(--bot-alert-trig-border) !important;
    border-left: 4px solid #ef4444 !important;
    background: var(--bot-alert-trig-bg) !important;
    box-shadow: var(--bot-alert-trig-shadow) !important;
}
[class*="st-key-alert_card_triggered_"] div[data-testid="stExpander"] > details > summary {
    background: var(--bot-alert-trig-sum) !important;
}
[class*="st-key-alert_card_triggered_"] div[data-testid="stExpander"] > details > summary:hover {
    background: var(--bot-alert-trig-sum-hover) !important;
}
/* Nested Check Logs expander inside Alert cards */
div[data-testid="stExpander"] div[data-testid="stExpander"] {
    border-radius: 8px !important;
    border-color: var(--bot-border-subtle) !important;
    border-left: 1px solid var(--bot-border-subtle) !important;
    background: var(--bot-surface-nested) !important;
    box-shadow: none !important;
    margin-top: 0.35rem !important;
    margin-bottom: 0 !important;
}
/* Research Orchestrator pills, action bar, and sortable tables */
.rb-pill-bar {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.35rem;
    margin: 0.15rem 0 0.45rem 0;
}
.rb-pill {
    display: inline-flex;
    align-items: center;
    gap: 0.25rem;
    font-size: 0.75rem;
    font-weight: 500;
    padding: 0.18rem 0.5rem;
    border-radius: 999px;
    background: var(--bot-surface-pill);
    border: 1px solid var(--bot-divider);
    color: var(--bot-text-body);
    white-space: nowrap;
}
.st-key-res_report_actions div[data-testid="stHorizontalBlock"] {
    display: flex !important;
    flex-direction: row !important;
    flex-wrap: nowrap !important;
    gap: 0.4rem !important;
    margin: 0.15rem 0 0.5rem 0 !important;
}
.st-key-res_report_actions :is([data-testid="stColumn"], [data-testid="column"]) {
    width: auto !important;
    min-width: 0 !important;
    flex: 1 1 0 !important;
}
.st-key-res_report_actions div[data-testid="stButton"] > button,
.st-key-res_report_actions div[data-testid="stDownloadButton"] > button {
    min-height: 36px !important;
    height: 36px !important;
    padding: 0.2rem 0.45rem !important;
    font-size: 0.82rem !important;
    width: 100% !important;
}
.surf-tbl-wrap {
    width: 100%;
    margin: 0.5rem 0 0.75rem 0;
    overflow-x: auto;
    border-radius: 10px;
    border: 1px solid var(--bot-border);
}
.surf-tbl {
    width: 100%;
    border-collapse: collapse;
    font-size: 13px;
    line-height: 1.42;
    text-align: left;
    font-variant-numeric: tabular-nums;
}
.surf-tbl th {
    background: var(--bot-surface-th);
    color: var(--bot-text-strong);
    font-weight: 600;
    font-size: 11.5px;
    text-transform: uppercase;
    letter-spacing: 0.03em;
    padding: 8px 10px;
    border-bottom: 1px solid var(--bot-border-strong);
    white-space: nowrap;
}
.surf-tbl th a {
    color: inherit;
    text-decoration: none;
    display: inline-flex;
    align-items: center;
    gap: 4px;
}
.surf-tbl td {
    padding: 7px 10px;
    border-bottom: 1px solid var(--bot-border-row);
    vertical-align: middle;
}
.surf-tbl td a {
    color: var(--bot-link);
    text-decoration: none;
    font-weight: 500;
}
.surf-tbl td a:hover { text-decoration: underline; }
.surf-sort-arrow { font-size: 11px; opacity: 0.7; }
.surf-tip-icon {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 15px;
    height: 15px;
    border-radius: 50%;
    background: var(--bot-badge-bg);
    color: var(--bot-accent);
    border: 1px solid var(--bot-badge-border);
    font-size: 10px;
    font-weight: 700;
    margin-left: 3px;
    position: relative;
    cursor: pointer;
}
.surf-tip-pop {
    display: none;
    position: absolute;
    bottom: calc(100% + 6px);
    left: 50%;
    transform: translateX(-50%);
    background: var(--bot-tip-bg);
    color: var(--bot-tip-fg);
    padding: 6px 9px;
    border-radius: 6px;
    font-size: 11.5px;
    width: max-content;
    max-width: 220px;
    z-index: 9999;
    white-space: normal;
    box-shadow: var(--bot-tip-shadow);
}
.surf-tip-icon:hover .surf-tip-pop,
.surf-tip-icon:focus .surf-tip-pop { display: block; }

/* Instant page-transition shell & accessible semantic skeletons */
.bot-sk-status {
    position: absolute;
    width: 1px;
    height: 1px;
    padding: 0;
    margin: -1px;
    overflow: hidden;
    clip-path: inset(50%);
    white-space: nowrap;
    border: 0;
}
#bot-nav-transition-shell {
    position: fixed;
    top: 0;
    bottom: 0;
    z-index: 45;
    background: var(--bot-bg);
    overflow-y: auto;
    pointer-events: auto;
}
#bot-nav-transition-shell[hidden] {
    display: none !important;
}
.bot-nav-shell-inner {
    max-width: 980px;
    margin: 0 auto;
    padding: calc(3.75rem + 0.9rem) 5rem 2rem 5rem;
    box-sizing: border-box;
}
.bot-nav-shell-heading {
    margin: 0 0 0.3rem 0;
    padding-top: 0.15rem;
    font-size: 1.55rem;
    font-weight: 700;
    line-height: 1.25;
    color: var(--bot-text);
}
.bot-nav-shell-heading--h1 {
    font-size: 1.95rem;
    line-height: 1.22;
}
.bot-nav-shell-subtitle {
    margin: 0 0 0.85rem 0;
    font-size: 0.88rem;
    line-height: 1.4;
    color: var(--bot-text-muted);
}
.bot-nav-shell-subtitle:empty {
    display: none;
}
.bot-sk-wrap[aria-busy="true"] {
    --sk-tone: var(--bot-sk-tone-fb);
    --sk-tone: var(--bot-sk-tone);
    --sk-hi: var(--bot-sk-hi-fb);
    --sk-hi: var(--bot-sk-hi);
    display: flex;
    flex-direction: column;
    gap: 0.65rem;
    margin: 0.35rem 0 0.5rem 0;
}
.bot-sk-btn-row {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 0.55rem;
}
.bot-sk-kpi-row {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 8px;
    max-width: 420px;
    width: 100%;
}
.bot-sk-tab-row {
    display: flex;
    flex-wrap: nowrap;
    gap: 0.75rem;
    padding-bottom: 0.45rem;
    border-bottom: 1px solid var(--bot-border);
}
.bot-sk-btn,
.bot-sk-card,
.bot-sk-bar,
.bot-sk-kpi,
.bot-sk-tab,
.bot-sk-line,
.bot-sk-table-head,
.bot-sk-panel {
    background-color: var(--sk-tone);
    border-radius: 9px;
}
.bot-sk-btn { height: 40px; width: 100%; }
.bot-sk-card { height: 82px; width: 100%; border-radius: 12px; }
.bot-sk-bar { height: 46px; width: 100%; border-radius: 10px; }
.bot-sk-kpi { height: 50px; border-radius: 8px; }
.bot-sk-tab { height: 22px; width: 78px; border-radius: 6px; opacity: 0.7; }
.bot-sk-tab--active { width: 92px; opacity: 1; }
.bot-sk-table-head { height: 34px; width: 100%; border-radius: 8px; }
.bot-sk-panel {
    display: flex;
    flex-direction: column;
    gap: 0.5rem;
    padding: 0.85rem;
    background-color: var(--bot-sk-panel-bg);
    border: 1px solid var(--bot-border-row);
    border-radius: 12px;
}
.bot-sk-line { height: 14px; width: 100%; border-radius: 6px; }
.bot-sk-line--mid { width: 78%; }
.bot-sk-line--short { width: 42%; }

@keyframes botSkShimmer {
    from { background-position: 180% 0; }
    to { background-position: -80% 0; }
}
@keyframes botShellReveal {
    from { opacity: 0.85; }
    to { opacity: 1; }
}
@media (prefers-reduced-motion: no-preference) {
    #bot-nav-transition-shell:not([hidden]) {
        animation: botShellReveal 120ms ease-out;
    }
    .bot-sk-wrap[aria-busy="true"] :is(.bot-sk-btn, .bot-sk-card, .bot-sk-bar, .bot-sk-kpi, .bot-sk-tab, .bot-sk-line, .bot-sk-table-head) {
        background-image: linear-gradient(110deg, transparent 20%, var(--sk-hi) 50%, transparent 80%);
        background-size: 200% 100%;
        background-attachment: fixed;
        animation: botSkShimmer 1.6s linear infinite;
    }
    html.bot-nav-streaming [data-testid="stMainBlockContainer"] {
        animation: botShellReveal 140ms ease-out;
    }
}
@media (forced-colors: active) {
    .bot-sk-wrap[aria-busy="true"] {
        --sk-tone: GrayText;
        --sk-hi: GrayText;
    }
    .bot-sk-wrap[aria-busy="true"] :is(.bot-sk-btn, .bot-sk-card, .bot-sk-bar, .bot-sk-kpi, .bot-sk-tab, .bot-sk-line, .bot-sk-table-head) {
        forced-color-adjust: none;
    }
}

/* Hide lingering stale remnants of previous page while new page streams in */
html.bot-nav-streaming [data-testid="stMainBlockContainer"] [data-stale="true"] {
    display: none !important;
}

/* Instant sidebar active-button swap on navigation click */
section[data-testid="stSidebar"] [class*="st-key-nav_page_"] div[data-testid="stButton"] > button.bot-nav-pending-active {
    background: var(--bot-nav-active-bg) !important;
    border: 1px solid var(--bot-nav-active-border) !important;
    box-shadow: var(--bot-nav-active-shadow) !important;
    color: var(--bot-nav-active-fg) !important;
}
section[data-testid="stSidebar"] [class*="st-key-nav_page_"] div[data-testid="stButton"] > button.bot-nav-pending-active p {
    color: var(--bot-nav-active-fg) !important;
}
section[data-testid="stSidebar"] [class*="st-key-nav_page_"] div[data-testid="stButton"] > button.bot-nav-pending-prev {
    background: var(--bot-nav-btn-bg) !important;
    border: 1px solid var(--bot-nav-btn-border) !important;
    box-shadow: none !important;
}

/* Defer off-screen rendering for long card/expander lists (strictly below the fold) */
[class*="st-key-overview_app_card_"]:nth-of-type(n + 5) {
    content-visibility: auto;
    contain-intrinsic-size: auto none auto 92px;
}
div[data-testid="stExpander"]:nth-of-type(n + 6) {
    content-visibility: auto;
    contain-intrinsic-size: auto none auto 54px;
}

@media (max-width: 768px) {
    .bot-theme-opt {
        height: 40px;
        font-size: 0.90rem;
    }
    .bot-nav-shell-inner {
        padding: calc(3.75rem + env(safe-area-inset-top, 0px) + 1rem) 0.75rem 1.75rem 0.75rem;
    }
    .bot-nav-shell-heading {
        font-size: 1.32rem;
    }
    .bot-nav-shell-heading--h1 {
        font-size: 1.5rem;
    }
}
</style>
"""


def inject_global_styles() -> None:
    """Injiziert ausschließlich statisches Layout-CSS (niemals Benutzereingaben)."""
    st.markdown(_STATIC_CSS, unsafe_allow_html=True)
