from __future__ import annotations

import numpy as np
import pandas as pd
import streamlit as st

st.title("Removed / breaking changes")

details_tab, implementation_tab = st.tabs(["Feature details", "Sample implementation & code"])

with details_tab:
    st.markdown(
        """
### What changed

Streamlit 1.58.0 removes two deprecated integrations/APIs:

1. `element.add_rows`
2. Built-in LangChain callback handler integration

These are not new visual features, but they are important migration items for apps that used older streaming-update patterns or older LangChain integrations.

### `element.add_rows` removal

The old pattern stored a returned chart/table element and appended rows into it later. In modern Streamlit apps, keep the data in Session State and rerender the chart from the updated data.

### LangChain callback handler removal

The built-in Streamlit/LangChain callback integration was removed. Use LangChain callbacks directly or stream tokens manually into Streamlit placeholders.

### Migration principle

Prefer explicit app state and explicit rendering. This makes reruns easier to reason about and fits Streamlit's declarative execution model better.
"""
    )

with implementation_tab:
    st.markdown("### Replacement pattern for `element.add_rows`")

    if "chart_df" not in st.session_state:
        st.session_state.chart_df = pd.DataFrame({"x": [0, 1, 2], "value": [1.0, 1.4, 1.2]}).set_index("x")

    if st.button("Append one generated chart row"):
        current = st.session_state.chart_df.copy()
        next_x = int(current.index.max()) + 1
        next_value = float(current["value"].iloc[-1] + np.random.default_rng().normal(0, 0.2))
        next_df = pd.DataFrame({"x": [next_x], "value": [next_value]}).set_index("x")
        st.session_state.chart_df = pd.concat([current, next_df])

    st.line_chart(st.session_state.chart_df)
    st.dataframe(st.session_state.chart_df.tail(10), width="stretch")

    st.markdown("### Minimal replacement code")
    st.code(
        """import pandas as pd
import streamlit as st

# Old style — removed in 1.58.0
# chart = st.line_chart(initial_df)
# chart.add_rows(next_df)

# New pattern: keep data in Session State and rerender
if "chart_df" not in st.session_state:
    st.session_state.chart_df = initial_df

if st.button("Append row"):
    st.session_state.chart_df = pd.concat([st.session_state.chart_df, next_df])

st.line_chart(st.session_state.chart_df)""",
        language="python",
    )

    st.markdown("### Manual token streaming replacement")
    st.code(
        """import streamlit as st

placeholder = st.empty()
text = ""

for token in token_stream:
    text += token
    placeholder.markdown(text)""",
        language="python",
    )
