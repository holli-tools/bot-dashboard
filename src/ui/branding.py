"""Branding-Helfer für Browser-Favicon und Sidebar-Header des Bot Dashboards."""

from __future__ import annotations

import base64
import html
from functools import lru_cache
from pathlib import Path

import streamlit as st

DEFAULT_FALLBACK_ICON: str = "🎛️"
DASHBOARD_ICON_PATH: Path = (
    Path(__file__).resolve().parents[2] / "assets" / "dashboard_icon.png"
)


def get_page_icon(icon_path: Path = DASHBOARD_ICON_PATH) -> str:
    """Liefert den Icon-Dateipfad für `st.set_page_config` oder ein Emoji-Fallback."""
    return str(icon_path) if icon_path.is_file() else DEFAULT_FALLBACK_ICON


@lru_cache(maxsize=4)
def load_icon_base64(icon_path: Path = DASHBOARD_ICON_PATH) -> str | None:
    """Lädt das PNG-Icon einmalig und liefert es Base64-kodiert (oder `None`)."""
    if not icon_path.is_file():
        return None
    return base64.b64encode(icon_path.read_bytes()).decode("ascii")


def render_sidebar_brand(
    version: str,
    icon_path: Path = DASHBOARD_ICON_PATH,
) -> None:
    """Rendert das Bot-Dashboard-Branding inkl. Icon und Version in der Sidebar."""
    icon_b64 = load_icon_base64(icon_path)
    if icon_b64 is None:
        st.title(f"{DEFAULT_FALLBACK_ICON} Bot Dashboard")
        st.caption(f"v{version} • Control Center")
        return

    safe_version = html.escape(version)
    st.markdown(
        f"""
        <div class="bot-brand-wrap">
            <img class="bot-brand-icon" src="data:image/png;base64,{icon_b64}" alt="Bot Dashboard"
                 width="38" height="38" />
            <div class="bot-brand-body">
                <div class="bot-brand-title">Bot Dashboard</div>
                <div class="bot-brand-sub">v{safe_version} • Control Center</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
