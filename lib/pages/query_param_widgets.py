from __future__ import annotations

import streamlit as st

st.title("Query-parameter-bound widgets + Session State")

details_tab, implementation_tab = st.tabs(["Feature details", "Sample implementation & code"])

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
- Keep values URL-friendly and avoid binding sensitive values.
- Use Session State for programmatic changes, then rerun when you want the URL to update immediately.
"""
    )

with implementation_tab:
    st.markdown("### Runnable URL synchronization demo")
    st.write("Change the controls, then use the buttons to update the same values programmatically. Watch the URL query parameters.")

    if "qp_role" not in st.session_state:
        st.session_state.qp_role = "Developer"
    if "qp_limit" not in st.session_state:
        st.session_state.qp_limit = 25
    if "qp_enabled" not in st.session_state:
        st.session_state.qp_enabled = True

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
        if st.button("Programmatically set Architect / 50 / True"):
            st.session_state.qp_role = "Architect"
            st.session_state.qp_limit = 50
            st.session_state.qp_enabled = True
            st.rerun()
    with right:
        if st.button("Programmatically set Product Owner / 10 / False"):
            st.session_state.qp_role = "Product Owner"
            st.session_state.qp_limit = 10
            st.session_state.qp_enabled = False
            st.rerun()

    st.subheader("Current query params")
    st.json(dict(st.query_params))

    st.markdown("### Minimal implementation")
    st.code(
        """import streamlit as st

if "role" not in st.session_state:
    st.session_state.role = "Developer"

st.selectbox(
    "Role",
    ["Developer", "Architect", "Data Scientist", "Product Owner"],
    key="role",
    bind="query-params",
)

if st.button("Set Architect"):
    st.session_state.role = "Architect"
    st.rerun()""",
        language="python",
    )
