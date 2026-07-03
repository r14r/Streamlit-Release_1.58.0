from __future__ import annotations

import streamlit as st

st.title("Query-parameter-bound widgets + Session State")

details_tab, implementation_tab = st.tabs(["Feature details", "Code"])

with details_tab:
    st.markdown(
        """
### What changed

Streamlit 1.58.0 improves query-parameter-bound widgets so the browser URL stays synchronized when their values are changed through Session State.

### Why it matters

URL-bound widgets are useful for shareable reports and reproducible dashboard states. Before this improvement, programmatic Session State changes could drift away from the URL. In 1.58.0, state-driven changes are reflected in query parameters more consistently.

### Good use cases

- Shareable dashboard filters.
- Deep links into a report state.
- Bookmarkable search screens.
- Persisting simple app state across refreshes.

### Practical notes

- Use `bind="query-params"` on supported widgets.
- Initialize Session State before creating the widget.
- Do not assign to `st.session_state.<widget_key>` after the widget with that key has already been instantiated in the same run.
- For programmatic updates, use callbacks such as `on_click`, because callbacks run before the next script execution creates the widget again.
- Keep values URL-friendly and avoid binding sensitive values.
"""
    )


def set_query_demo_state(role: str, limit: int, enabled: bool) -> None:
    """Update widget state safely from a callback.

    Streamlit does not allow modifying a widget key after the widget has been
    instantiated in the same script run. Button callbacks are safe here because
    they execute before the script reruns and before the selectbox/slider/toggle
    are recreated.
    """
    st.session_state.qp_role = role
    st.session_state.qp_limit = limit
    st.session_state.qp_enabled = enabled


with implementation_tab:
    st.markdown("### Runnable URL synchronization demo")
    st.write(
        "Change the controls, then use the buttons to update the same values "
        "programmatically. Watch the URL query parameters."
    )

    # Initialize defaults before creating the widgets.
    st.session_state.setdefault("qp_role", "Developer")
    st.session_state.setdefault("qp_limit", 25)
    st.session_state.setdefault("qp_enabled", True)

    cols = st.columns(3)
    with cols[0]:
        role = st.selectbox(
            "Role",
            ["Developer", "Architect", "Data Scientist", "Product Owner"],
            key="qp_role",
            bind="query-params",
        )
    with cols[1]:
        limit = st.slider("Limit", 1, 100, key="qp_limit", bind="query-params")
    with cols[2]:
        enabled = st.toggle("Enabled", key="qp_enabled", bind="query-params")

    st.write({"role": role, "limit": limit, "enabled": enabled})

    left, right = st.columns(2)
    with left:
        st.button(
            "Programmatically set Architect / 50 / True",
            on_click=set_query_demo_state,
            args=("Architect", 50, True),
        )
    with right:
        st.button(
            "Programmatically set Product Owner / 10 / False",
            on_click=set_query_demo_state,
            args=("Product Owner", 10, False),
        )

    st.subheader("Current query params")
    st.json(dict(st.query_params))

    st.markdown("### Correct implementation pattern")
    st.code(
        '''import streamlit as st


def set_role(role: str) -> None:
    # Safe: this callback runs before the script reruns and recreates the widget.
    st.session_state.role = role


# Safe: initialize state before widget creation.
st.session_state.setdefault("role", "Developer")

st.selectbox(
    "Role",
    ["Developer", "Architect", "Data Scientist", "Product Owner"],
    key="role",
    bind="query-params",
)

st.button("Set Architect", on_click=set_role, args=("Architect",))''',
        language="python",
    )

    st.markdown("### Anti-pattern that causes the error")
    st.code(
        '''import streamlit as st

st.selectbox("Role", ["Developer", "Architect"], key="role", bind="query-params")

if st.button("Set Architect"):
    # Error: the widget with key="role" already exists in this run.
    st.session_state.role = "Architect"
    st.rerun()''',
        language="python",
    )
