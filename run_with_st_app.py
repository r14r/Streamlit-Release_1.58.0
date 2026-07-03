from __future__ import annotations

import inspect
import logging
from pathlib import Path

import streamlit as st

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("streamlit_158_demo")

APP_FILE = Path(__file__).with_name("app.py")


def custom_exception_handler(exc: Exception) -> None:
    """Example global script exception handler for st.App-based starts."""
    logger.exception("Unhandled Streamlit script error", exc_info=exc)
    st.error("A controlled application error was captured by the custom handler.")
    st.exception(exc)


def build_app() -> object:
    """Build st.App using feature detection for the handler parameter name."""
    if not hasattr(st, "App"):
        raise RuntimeError("st.App is not available. Install Streamlit 1.58.0 or newer.")

    signature = inspect.signature(st.App)
    kwargs = {}
    for candidate in (
        "script_exception_handler",
        "exception_handler",
        "on_script_exception",
        "on_exception",
    ):
        if candidate in signature.parameters:
            kwargs[candidate] = custom_exception_handler
            break

    return st.App(str(APP_FILE), **kwargs)


if __name__ == "__main__":
    app = build_app()
    if hasattr(app, "run"):
        app.run()
    else:
        raise RuntimeError("The detected st.App object has no run() method.")
