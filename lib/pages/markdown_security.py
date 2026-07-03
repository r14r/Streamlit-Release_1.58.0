from __future__ import annotations

import streamlit as st

st.title("Markdown URL hardening")

details_tab, implementation_tab = st.tabs(["Feature details", "Sample implementation & code"])

with details_tab:
    st.markdown(
        """
### What changed

Streamlit 1.58.0 blocks unsafe Markdown link protocols such as `javascript:` and `vbscript:`.

### Why it matters

Many Streamlit apps render Markdown from user input, files, LLM output, CMS content, or database records. Blocking executable URL schemes reduces the chance that untrusted Markdown becomes a clickable script execution vector.

### Good use cases

- Rendering LLM-generated Markdown.
- Showing Markdown imported from uploaded files.
- Displaying user-generated notes or documentation.
- Building admin tools that preview external Markdown content.

### Practical notes

- This hardening is useful but not a full content-sanitization strategy.
- Continue validating or sanitizing untrusted HTML when `unsafe_allow_html=True` is used.
- Prefer explicit allowlists for links in high-risk apps.
"""
    )

with implementation_tab:
    st.markdown("### Runnable Markdown rendering demo")

    safe = "[Safe Streamlit docs link](https://docs.streamlit.io)"
    unsafe_js = "[Unsafe javascript link](javascript:alert('blocked'))"
    unsafe_vbs = "[Unsafe vbscript link](vbscript:msgbox('blocked'))"

    st.subheader("Rendered Markdown")
    st.markdown(safe)
    st.markdown(unsafe_js)
    st.markdown(unsafe_vbs)

    st.subheader("Raw Markdown strings")
    st.code("\n".join([safe, unsafe_js, unsafe_vbs]), language="markdown")

    st.info("The unsafe links should not execute as browser script when rendered by Streamlit 1.58.0.", icon="🔒")

    st.markdown("### Minimal implementation")
    st.code(
        """import streamlit as st

user_markdown = "[Unsafe javascript link](javascript:alert('blocked'))"
st.markdown(user_markdown)

# Still validate untrusted content, especially if using HTML rendering.
# Avoid unsafe_allow_html=True unless you control or sanitize the input.""",
        language="python",
    )
