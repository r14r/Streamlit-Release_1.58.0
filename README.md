# Streamlit 1.58.0 Feature Demo

![Streamlit 1.58.0 Feature Demo repository preview](assets/github-repository-preview.png)

A compact Streamlit app that demonstrates the main user-facing and developer-facing additions in Streamlit `1.58.0`.

Source release notes: <https://docs.streamlit.io/develop/quick-reference/release-notes>

## Implemented pages

Each feature page has two tabs:

1. **Feature details** — detailed explanation, use cases, and migration notes.
2. **Code** — runnable example plus code snippet.

Covered pages:

- `parallel=True` for `@st.fragment`
- `st.pagination`
- `streamlit skills` CLI command
- `st.App` custom script error handling
- compact `type` for `st.expander` and `st.status`
- query-parameter-bound widgets synchronized through Session State
- Markdown URL hardening for `javascript:` / `vbscript:` links
- removed / breaking changes page for deprecated removals

## Run

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

With `just`:

```bash
just install
just run
```

## `st.App` custom error handler demo

`st.App` is primarily an app-server entry point, so the main navigation app links to a separate demo runner:

```bash
python run_with_st_app.py
```

## Validation

```bash
just check
```

The demo code uses feature detection where practical, so the app can show a helpful message if it is accidentally run with an older Streamlit version.
