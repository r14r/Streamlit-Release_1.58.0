from __future__ import annotations

import streamlit as st

st.set_page_config(
    page_title="Streamlit 1.58.0 Feature Demo",
    page_icon="🚀",
    layout="wide",
)

PAGES = {
    "Overview": [
        st.Page("lib/pages/overview.py", title="Release overview", icon=":material/home:", default=True),
    ],
    "Highlights": [
        st.Page("lib/pages/parallel_fragments.py", title="Parallel fragments", icon=":material/bolt:"),
        st.Page("lib/pages/pagination.py", title="st.pagination", icon=":material/view_carousel:"),
        st.Page("lib/pages/skills_cli.py", title="streamlit skills", icon=":material/school:"),
    ],
    "Notable changes": [
        st.Page("lib/pages/app_error_handling.py", title="st.App error handling", icon=":material/bug_report:"),
        st.Page("lib/pages/compact_containers.py", title="Compact containers", icon=":material/compress:"),
        st.Page("lib/pages/query_param_widgets.py", title="Query-param widgets", icon=":material/link:"),
        st.Page("lib/pages/markdown_security.py", title="Markdown URL hardening", icon=":material/security:"),
        st.Page("lib/pages/removed_features.py", title="Removed features", icon=":material/delete:"),
    ],
}

with st.sidebar:
    st.caption("Requires Streamlit 1.58.0")
    st.code("pip install streamlit==1.58.0", language="bash")

page = st.navigation(PAGES, position="sidebar")
page.run()
