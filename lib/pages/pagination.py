from __future__ import annotations

import math

import numpy as np
import pandas as pd
import streamlit as st

st.title("`st.pagination`")

details_tab, implementation_tab = st.tabs(["Feature details", "Sample implementation & code"])

with details_tab:
    st.markdown(
        """
### What changed

Streamlit 1.58.0 introduces `st.pagination`, a native widget for paged interfaces. It returns the currently selected page as a **1-indexed** integer.

### Function shape

```python
st.pagination(
    num_pages,
    *,
    default=1,
    max_visible_pages=7,
    width="content",
    key=None,
    on_change=None,
    args=None,
    kwargs=None,
    disabled=False,
    bind=None,
)
```

### Why it matters

Before this widget, pagination usually required custom Session State code with previous/next buttons, bounds checking, and manual page-number rendering. `st.pagination` centralizes that UI and state behavior.

### Good use cases

- DataFrame paging.
- Search results.
- Long logs or audit records.
- Gallery-style page navigation.
- Query-parameter-bound paged reports.

### Practical notes

- Page numbers are **1-indexed**, not 0-indexed.
- `max_visible_pages=0` shows only previous/next arrows.
- `max_visible_pages=None` removes the explicit cap, though responsive layout can still reduce visible buttons.
- Use `width="stretch"` when the pagination control should occupy the parent container width.
"""
    )

with implementation_tab:
    st.markdown("### Runnable DataFrame pagination demo")

    rows = st.slider("Rows in sample dataset", 25, 500, 125, 25)
    page_size = st.select_slider("Rows per page", options=[5, 10, 20, 25, 50], value=10)
    max_visible = st.slider("Max visible page buttons", 0, 15, 7)

    rng = np.random.default_rng(1580)
    df = pd.DataFrame(
        {
            "id": np.arange(1, rows + 1),
            "category": rng.choice(["AI", "Data", "Frontend", "Backend"], rows),
            "score": rng.normal(75, 11, rows).round(2),
            "risk": rng.choice(["low", "medium", "high"], rows, p=[0.55, 0.30, 0.15]),
        }
    )

    num_pages = max(1, math.ceil(len(df) / page_size))
    page = st.pagination(num_pages, max_visible_pages=max_visible, key="demo_page", width="stretch")
    start = (page - 1) * page_size
    end = start + page_size

    st.write(f"Showing rows **{start + 1}–{min(end, len(df))}** of **{len(df)}**. Selected page: **{page}/{num_pages}**.")
    st.dataframe(df.iloc[start:end], hide_index=True, width="stretch")

    st.markdown("### Minimal implementation")
    st.code(
        """import math
import streamlit as st

page_size = 10
num_pages = max(1, math.ceil(len(df) / page_size))
page = st.pagination(num_pages, max_visible_pages=7, width="stretch")

start = (page - 1) * page_size
end = start + page_size
st.dataframe(df.iloc[start:end], hide_index=True, width="stretch")""",
        language="python",
    )
