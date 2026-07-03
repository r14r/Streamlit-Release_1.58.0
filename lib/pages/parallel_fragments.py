from __future__ import annotations

import random
import time
from datetime import datetime

import streamlit as st

st.title("`@st.fragment(parallel=True)`")

details_tab, implementation_tab = st.tabs(["Feature details", "Sample implementation & code"])

with details_tab:
    st.markdown(
        """
### What changed

Streamlit 1.58.0 adds the `parallel` parameter to `@st.fragment`. With `parallel=True`, the fragment is dispatched to a thread pool during full app reruns and can execute concurrently with other parallel fragments and the rest of the script.

### Why it matters

Before this release, expensive independent UI regions often serialized the whole rerun. Parallel fragments let you keep independent panels responsive, especially for dashboards, polling views, status panels, agent traces, or slow API-backed sections.

### Good use cases

- Independent data cards that call different APIs.
- Monitoring panels where one slow panel should not block all panels.
- AI or automation dashboards where different fragments poll different services.
- Background-style status sections that are independent from the main input form.

### Important constraints

- Avoid mutating the same shared object from multiple fragments without synchronization.
- Do not write to containers created outside the fragment during parallel execution.
- Sidebar writes should happen by calling the fragment inside a `with st.sidebar` block, not from inside the fragment itself.
- Fragment-only reruns triggered by widget interaction remain deterministic and sequential.
"""
    )

with implementation_tab:
    st.markdown("### Runnable demo")
    st.write("Set two simulated workloads and rerun. The timestamps should overlap when parallel execution is active.")

    sleep_a = st.slider("Fragment A simulated workload", 0.0, 3.0, 1.2, 0.1)
    sleep_b = st.slider("Fragment B simulated workload", 0.0, 3.0, 1.8, 0.1)

    left, right = st.columns(2)

    @st.fragment(parallel=True)
    def worker_fragment(name: str, seconds: float) -> None:
        started = datetime.now().strftime("%H:%M:%S.%f")[:-3]
        time.sleep(seconds)
        ended = datetime.now().strftime("%H:%M:%S.%f")[:-3]
        st.metric(f"Fragment {name} duration", f"{seconds:.1f}s")
        st.write({"started": started, "ended": ended, "sample": round(random.random(), 4)})

    with left:
        st.subheader("Fragment A")
        worker_fragment("A", sleep_a)

    with right:
        st.subheader("Fragment B")
        worker_fragment("B", sleep_b)

    st.info("On a full rerun, both fragments can execute concurrently. Compare the start/end timestamps.", icon="ℹ️")

    st.markdown("### Minimal implementation")
    st.code(
        """import time
import streamlit as st

@st.fragment(parallel=True)
def slow_panel(name: str, seconds: float) -> None:
    time.sleep(seconds)
    st.metric(f"{name} done", f"{seconds:.1f}s")

col1, col2 = st.columns(2)
with col1:
    slow_panel("API A", 1.5)
with col2:
    slow_panel("API B", 1.5)""",
        language="python",
    )
