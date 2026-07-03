VENV := env_var_or_default("VENV", ".venv/python")
PY   := VENV + "/bin/python"
PIP  := VENV + "/bin/pip"

_default:
    just --list

venv:
    python3 -m venv {{VENV}}
    {{PIP}} install --upgrade pip

install:
    {{PIP}} install -r requirements.txt

setup: venv install

run:
    {{PY}} -m streamlit run app.py

run-app-object:
    {{PY}} run_with_st_app.py

skills-help:
    {{PY}} -m streamlit skills --help

check:
    {{PY}} -m py_compile app.py run_with_st_app.py lib/pages/*.py
