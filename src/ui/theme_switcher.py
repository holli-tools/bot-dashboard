"""Components v2 theme sync observer and sidebar Light/Dark switcher."""

from __future__ import annotations

import logging
from typing import Any

import streamlit as st

from src.ui.theme_switcher_js import (
    THEME_BRIDGE_JS,
    THEME_SWITCH_CSS,
    THEME_SWITCH_HTML,
    THEME_SYNC_CSS,
    THEME_SYNC_HTML,
)

logger = logging.getLogger(__name__)

_SYNC_COMPONENT_NAME = "bot_dashboard_theme_sync"
_CONTROL_COMPONENT_NAME = "bot_dashboard_theme_switcher"
_SYNC_MOUNT_KEY = "theme_sync_bridge"
_CONTROL_MOUNT_KEY = "sidebar_theme_switcher"

_SYNC_COMPONENT: Any = None
_CONTROL_COMPONENT: Any = None


def _get_sync_component() -> Any:
    global _SYNC_COMPONENT
    if _SYNC_COMPONENT is None and hasattr(st, "components") and hasattr(st.components, "v2"):
        _SYNC_COMPONENT = st.components.v2.component(
            _SYNC_COMPONENT_NAME,
            html=THEME_SYNC_HTML,
            css=THEME_SYNC_CSS,
            js=THEME_BRIDGE_JS,
            isolate_styles=False,
        )
    return _SYNC_COMPONENT


def _get_control_component() -> Any:
    global _CONTROL_COMPONENT
    if _CONTROL_COMPONENT is None and hasattr(st, "components") and hasattr(st.components, "v2"):
        _CONTROL_COMPONENT = st.components.v2.component(
            _CONTROL_COMPONENT_NAME,
            html=THEME_SWITCH_HTML,
            css=THEME_SWITCH_CSS,
            js=THEME_BRIDGE_JS,
            isolate_styles=False,
        )
    return _CONTROL_COMPONENT


def render_theme_sync_bridge() -> None:
    """Mounts a zero-height observer that mirrors Streamlit's active theme onto `<html>`."""
    component = _get_sync_component()
    if component is None:
        return
    try:
        component(key=_SYNC_MOUNT_KEY, data={"mode": "sync"}, height="content")
    except Exception as exc:  # noqa: BLE001
        logger.debug("Theme sync bridge could not be mounted: %s", exc)


def render_sidebar_theme_switcher() -> None:
    """Renders the compact Light/Dark radiogroup switcher in the sidebar."""
    component = _get_control_component()
    if component is None:
        return
    try:
        component(key=_CONTROL_MOUNT_KEY, data={"mode": "control"}, height="content")
    except Exception as exc:  # noqa: BLE001
        logger.debug("Sidebar theme switcher could not be mounted: %s", exc)
