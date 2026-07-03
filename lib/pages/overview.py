from __future__ import annotations

import streamlit as st

st.title("Streamlit 1.58.0 feature demo")
st.caption("Release date: May 28, 2026")

details_tab, implementation_tab = st.tabs(["Feature details", "Sample implementation & code"])

with details_tab:
    st.markdown(
        """
This app demonstrates the main user-facing and developer-facing additions in Streamlit **1.58.0**. Each feature page follows the same layout:

1. **Feature details** — what changed, when to use it, and migration notes.
2. **Sample implementation & code** — a runnable demo plus the relevant source snippet.

### Covered release-note items

| Area | Page | Feature / change |
|---|---|---|
| Highlight | Parallel fragments | `@st.fragment(parallel=True)` |
| Highlight | Pagination | `st.pagination` |
| Highlight | Skills CLI | `streamlit skills` |
| Notable | App error handling | `st.App` custom script exception handling |
| Notable | Compact containers | `type="compact"` for `st.expander` and `st.status` |
| Other | Query-param widgets | URL synchronization when Session State changes bound widgets |
| Other | Markdown security | Blocking unsafe Markdown protocols such as `javascript:` and `vbscript:` |
| Breaking / migration | Removed features | `element.add_rows` and LangChain callback integration removal |
"""
    )

with implementation_tab:
    st.markdown("### Project layout")
    st.code(
        """streamlit_158_features_demo/
├── app.py
├── run_with_st_app.py
├── requirements.txt
├── Justfile
├── README.md
└── lib/pages/
    ├── overview.py
    ├── parallel_fragments.py
    ├── pagination.py
    ├── skills_cli.py
    ├── app_error_handling.py
    ├── compact_containers.py
    ├── query_param_widgets.py
    ├── markdown_security.py
    └── removed_features.py""",
        language="text",
    )

    st.markdown("### Main navigation implementation")
    st.code(
        """import streamlit as st

PAGES = {
    "Overview": [
        st.Page("lib/pages/overview.py", title="Release overview", default=True),
    ],
    "Highlights": [
        st.Page("lib/pages/parallel_fragments.py", title="Parallel fragments"),
        st.Page("lib/pages/pagination.py", title="st.pagination"),
        st.Page("lib/pages/skills_cli.py", title="streamlit skills"),
    ],
}

page = st.navigation(PAGES, position="sidebar")
page.run()""",
        language="python",
    )
