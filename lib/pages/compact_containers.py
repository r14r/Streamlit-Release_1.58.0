from __future__ import annotations

import time

import streamlit as st

st.title('Compact `type` for `st.expander` and `st.status`')

details_tab, implementation_tab = st.tabs(["Feature details", "Sample implementation & code"])

with details_tab:
    st.markdown(
        """
### What changed

Streamlit 1.58.0 adds a `type` parameter to `st.expander` and `st.status`. The main new value is `type="compact"`.

### Why it matters

Dense Streamlit apps often need collapsible diagnostic or progress sections without adding heavy visual blocks. Compact containers are useful for agent traces, log details, validation output, or inline status history.

### `st.status` type values

- `type="default"` — bordered status container with background.
- `type="compact"` — minimal inline toggle, useful for AI reasoning or task progress.

### Good use cases

- Agent/tool execution traces.
- Multi-step workflow panels.
- Compact validation details under a form.
- Small diagnostic expanders inside dashboards.
"""
    )

with implementation_tab:
    st.markdown("### Runnable visual comparison")

    left, right = st.columns(2)

    with left:
        st.subheader("Default style")
        with st.expander("Default expander", expanded=True):
            st.write("This is the traditional expander presentation.")

        with st.status("Default status block", expanded=True) as status:
            st.write("Step 1: collect inputs")
            st.write("Step 2: run analysis")
            status.update(label="Default status block complete", state="complete")

    with right:
        st.subheader("Compact style")
        with st.expander("Compact expander", expanded=True, type="compact"):
            st.write("This uses `type='compact'`.")

        with st.status("Compact status block", expanded=True, type="compact") as status:
            st.write("Step 1: collect inputs")
            st.write("Step 2: run analysis")
            time.sleep(0.2)
            status.update(label="Compact status block complete", state="complete")

    st.markdown("### Minimal implementation")
    st.code(
        """import streamlit as st

with st.expander("Compact details", expanded=False, type="compact"):
    st.write("Dense details without a heavy visual block.")

with st.status("Agent step", expanded=True, type="compact") as status:
    st.write("Tool call finished")
    status.update(label="Agent step complete", state="complete")""",
        language="python",
    )
