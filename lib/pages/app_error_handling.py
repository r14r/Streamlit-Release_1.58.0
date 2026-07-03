from __future__ import annotations

import streamlit as st

st.title("`st.App` custom script error handling")

details_tab, implementation_tab = st.tabs(["Feature details", "Sample implementation & code"])

with details_tab:
    st.markdown(
        """
### What changed

Streamlit 1.58.0 adds custom script error handling support to `st.App`. This lets a self-hosted app attach custom logic when an unhandled script exception occurs.

### Why it matters

For production apps, the default red exception output is not enough. A custom handler lets you log exception context, send alerts, write telemetry, or render a controlled failure message.

### Good use cases

- Logging unhandled exceptions to a file, database, Sentry, Slack, or internal monitoring system.
- Displaying a safer user-facing error message while preserving internal diagnostics.
- Capturing page/user/app context for production incident analysis.

### Practical notes

- This is a startup/runtime feature, not a widget to place in a page.
- Run the included `run_with_st_app.py` file to test the pattern.
- The included runner uses feature detection for the exception-handler argument name so the project fails more gracefully across minor API changes.
"""
    )

with implementation_tab:
    st.markdown("### Runnable project demo")
    st.write("Run this separate entry point from the terminal:")
    st.code("python run_with_st_app.py", language="bash")

    st.markdown("### `run_with_st_app.py` pattern")
    st.code(
        """from __future__ import annotations

import inspect
import logging
from pathlib import Path

import streamlit as st

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("streamlit_158_demo")
APP_FILE = Path(__file__).with_name("app.py")


def custom_exception_handler(exc: Exception) -> None:
    logger.exception("Unhandled Streamlit script error", exc_info=exc)
    st.error("A controlled application error was captured by the custom handler.")
    st.exception(exc)


def build_app() -> object:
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
    app.run()""",
        language="python",
    )

    st.markdown("### Page-local exception test")
    st.warning("This button raises a normal page exception. Use `run_with_st_app.py` to test the global handler.", icon="⚠️")
    if st.button("Raise a normal page exception"):
        raise RuntimeError("This exception is intentionally raised from the page to test error rendering.")
