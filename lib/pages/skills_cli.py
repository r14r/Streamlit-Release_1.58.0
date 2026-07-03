from __future__ import annotations

import shutil
import subprocess
import sys

import streamlit as st

st.title("`streamlit skills` CLI")

details_tab, implementation_tab = st.tabs(["Feature details", "Sample implementation & code"])

with details_tab:
    st.markdown(
        """
### What changed

Streamlit 1.58.0 adds the `streamlit skills` command. It is a developer-facing CLI entry point for installing AI-agent skills.

### Why it matters

This is not a visual widget. It belongs to your development workflow. The intent is to make Streamlit project skills discoverable and installable from the Streamlit CLI, especially when AI coding agents or assistants need project-specific guidance.

### Good use cases

- Standardizing project setup instructions for agentic coding tools.
- Installing reusable skills into a local Streamlit development environment.
- Creating reproducible team workflows around Streamlit app patterns.

### Practical notes

- Run it from a terminal, not from a normal Streamlit UI page.
- Use `streamlit skills --help` to inspect available subcommands in the installed Streamlit version.
- Treat skills as development assets; keep project-specific instructions versioned with the repository.
"""
    )

with implementation_tab:
    st.markdown("### Runnable CLI inspection demo")
    st.write("This button executes `streamlit skills --help` from the current Python environment.")
    st.code("streamlit skills --help", language="bash")

    if st.button("Run `streamlit skills --help`"):
        streamlit_bin = shutil.which("streamlit")
        cmd = [streamlit_bin, "skills", "--help"] if streamlit_bin else [sys.executable, "-m", "streamlit", "skills", "--help"]
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=10, check=False)
            st.write("Exit code:", result.returncode)
            st.code(result.stdout or result.stderr or "No output", language="text")
        except Exception as exc:
            st.exception(exc)

    st.markdown("### Terminal usage pattern")
    st.code(
        """# Inspect command help
streamlit skills --help

# Inspect a subcommand when available
streamlit skills install --help

# Example installation pattern; exact skill identifiers depend on Streamlit's skill registry/package
streamlit skills install <skill-name>""",
        language="bash",
    )

    st.markdown("### Optional Python wrapper")
    st.code(
        """import subprocess
import sys

result = subprocess.run(
    [sys.executable, "-m", "streamlit", "skills", "--help"],
    capture_output=True,
    text=True,
    check=False,
)
print(result.stdout or result.stderr)""",
        language="python",
    )
