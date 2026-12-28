"""Tests for Light/Dark dual-theme configuration, CSS tokens, and switcher component."""

from __future__ import annotations

import re
import tomllib
from pathlib import Path
from unittest.mock import MagicMock

import pytest
from src.ui import theme_switcher
from src.ui.branding import render_sidebar_brand
from src.ui.styles import _STATIC_CSS
from src.ui.task_overlay import INSTANT_OVERLAY_HTML
from src.ui.theme_switcher_js import (
    THEME_BRIDGE_JS,
    THEME_SWITCH_HTML,
    THEME_SYNC_CSS,
    THEME_SYNC_HTML,
)
from src.ui.views.alerts_formatters import build_rule_info_html
from streamlit.testing.v1 import AppTest

_HEX_COLOR_RE = re.compile(r"^#[0-9a-fA-F]{6}$")


def test_config_toml_defines_dual_light_and_dark_themes() -> None:
    cfg_path = Path(".streamlit/config.toml")
    data = tomllib.loads(cfg_path.read_text(encoding="utf-8"))
    theme = data["theme"]
    assert "dark" in theme and "light" in theme
    assert "backgroundColor" not in theme

    for variant in ("dark", "light"):
        section = theme[variant]
        for key in ("primaryColor", "backgroundColor", "secondaryBackgroundColor", "textColor"):
            assert _HEX_COLOR_RE.match(str(section[key])), f"Invalid {variant}.{key}"

    assert theme["dark"]["backgroundColor"].lower() != theme["light"]["backgroundColor"].lower()


def test_styles_define_theme_tokens_and_switcher_classes() -> None:
    for selector in (
        ":root {",
        ':root[data-bot-theme="light"]',
        "html.bot-theme-menu-silenced",
        ".bot-theme-switch",
        ".bot-theme-opt",
        ".bot-brand-title",
        ".bot-brand-sub",
        ".ab-rule-desc",
        ".ab-rule-meta",
        ".ab-rule-link",
        ".ai-instant-sub",
        ".bot-dash-theme-sync",
        "rgba(148, 163, 184, 0.40)",
    ):
        assert selector in _STATIC_CSS


def test_theme_switcher_markup_and_js_hooks() -> None:
    assert "bot-dash-theme-sync" in THEME_SYNC_HTML
    assert "display: none" in THEME_SYNC_CSS
    assert 'role="radiogroup"' in THEME_SWITCH_HTML
    assert 'role="radio"' in THEME_SWITCH_HTML
    assert 'data-theme-target="light"' in THEME_SWITCH_HTML
    assert 'data-theme-target="dark"' in THEME_SWITCH_HTML

    for js_hook in (
        "stMainMenuButton",
        "stMainMenuItem-theme-",
        "stThemeSwitcher",
        "stMainMenuPopover",
        "dataset.botTheme",
        "bot-theme-menu-silenced",
        "stActiveTheme-",
        "MutationObserver",
        "prefers-color-scheme",
        "ArrowLeft",
        "ArrowRight",
    ):
        assert js_hook in THEME_BRIDGE_JS


def test_ui_helpers_avoid_hardcoded_dark_inline_colors() -> None:
    from src.alerts.enums import DetectorType
    from src.alerts.models import AlertRule

    assert "#94a3b8" not in INSTANT_OVERLAY_HTML
    assert "ai-instant-sub" in INSTANT_OVERLAY_HTML

    rule = AlertRule(
        id="r-theme",
        title="Theme Test",
        user_prompt="Check",
        detector_type=DetectorType.PAGE_CHANGE,
        target_url="https://example.com/price",
    )
    info_html = build_rule_info_html(rule)
    assert "ab-rule-link" in info_html
    assert "#60a5fa" not in info_html

    captured: list[str] = []
    orig_md = theme_switcher.st.markdown
    try:
        theme_switcher.st.markdown = lambda body, **_kw: captured.append(str(body))  # type: ignore[assignment]
        render_sidebar_brand("0.54.0")
    finally:
        theme_switcher.st.markdown = orig_md  # type: ignore[assignment]

    assert len(captured) == 1
    brand_html = captured[0]
    assert "bot-brand-title" in brand_html
    assert "#F8FAFC" not in brand_html
    assert "rgba(248,250,252" not in brand_html


def test_render_helpers_handle_components_and_failures(monkeypatch: pytest.MonkeyPatch) -> None:
    sync_mock = MagicMock()
    control_mock = MagicMock()
    monkeypatch.setattr(theme_switcher, "_get_sync_component", lambda: sync_mock)
    monkeypatch.setattr(theme_switcher, "_get_control_component", lambda: control_mock)

    theme_switcher.render_theme_sync_bridge()
    theme_switcher.render_sidebar_theme_switcher()

    sync_mock.assert_called_once_with(key="theme_sync_bridge", data={"mode": "sync"}, height="content")
    control_mock.assert_called_once_with(
        key="sidebar_theme_switcher", data={"mode": "control"}, height="content"
    )

    monkeypatch.setattr(theme_switcher, "_get_sync_component", lambda: None)
    monkeypatch.setattr(theme_switcher, "_get_control_component", lambda: None)
    theme_switcher.render_theme_sync_bridge()
    theme_switcher.render_sidebar_theme_switcher()


def test_apptest_sidebar_mounts_switcher_without_extra_buttons(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("BRAIN_SQLITE_PATH", str(tmp_path / "theme_brain.db"))
    monkeypatch.setenv("ALERT_BOT_SQLITE_PATH", str(tmp_path / "theme_alerts.db"))
    monkeypatch.setenv("RESEARCH_BOT_SQLITE_PATH", str(tmp_path / "theme_research.db"))
    monkeypatch.setenv("SQLITE_PATH", ":memory:")
    monkeypatch.setenv("APP_PASSWORD", "SecretAdminPass123!")

    def _app() -> None:
        from unittest.mock import patch

        import streamlit as st
        from src.security.auth import generate_admin_token
        from src.ui.app import run_streamlit_app

        st.session_state["auth_token"] = generate_admin_token("SecretAdminPass123!")
        with patch("src.checks.coordinator.FleetCheckCoordinator.check_all_apps", return_value=[]):
            run_streamlit_app()

    at = AppTest.from_function(_app, default_timeout=20).run()
    assert not at.exception
    assert [b.proto.icon for b in at.sidebar.button] == ["📡", "🔔", "🔬", "🗄️", "🧠", "🚪"]
    assert any("Bot Dashboard" in t.value for t in at.title)

    alerts_btn = next(b for b in at.sidebar.button if b.label == "Alerts")
    at = alerts_btn.click().run()
    assert not at.exception
    assert any("🔔 Alerts" in h.value for h in at.header)
