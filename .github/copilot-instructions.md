<!-- Copilot / AI agent guidance for Dashboard_vendas -->
# Copilot instructions — Dashboard_vendas

This repository is a minimal Streamlit sales dashboard. Below are focused, actionable notes to help an AI coding assistant be immediately productive.

1) Big picture
- **Framework**: Single-page Streamlit app in [app.py](app.py#L1). Visuals use `plotly.express`.
- **Data layer**: `dataset.py` loads JSON from [dados/vendas.json](dados/vendas.json) into a single pandas `DataFrame` `df` that is imported by `app.py` (pattern: module-level `df`). See [dataset.py](dataset.py#L1).
- **Why this structure**: The app expects `dataset.py` to prepare a ready-to-use `df` (date parsing, basic cleaning). Keep data loading/transform in `dataset.py` and UI + plotting in `app.py`.

2) Key files and examples
- `app.py` — Streamlit entrypoint; import `df` and create figures with `px` then `st.write`/`st.plotly_chart`. See [app.py](app.py#L1).
- `dataset.py` — opens `dados/vendas.json`, constructs `df`, and coerces `Data da Compra` to datetime. Example pattern:

```py
from dataset import df
# use existing columns like 'Data da Compra'
fig = px.histogram(df, x='Data da Compra')
st.plotly_chart(fig)
```

3) Data conventions
- Data file location: add or update JSON only under `dados/`.
- Column names use Portuguese (e.g. `Data da Compra`). Preserve these exact strings when referencing columns.
- `dataset.py` currently exposes a top-level `df` variable — follow this convention instead of reloading files in `app.py`.

4) Development / run workflow
- Activate virtualenv (repo contains `.venv`). Typical commands (Windows PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
pip install streamlit pandas plotly
streamlit run app.py
```

- If adding dependencies, update repo README or provide a `requirements.txt` (not present currently).

5) Project-specific patterns for edits
- Keep data parsing centralized in `dataset.py` (dates, type conversions, small derived columns). Example: add a monthly column there:

```py
df['mes'] = df['Data da Compra'].dt.to_period('M')
```

- UI changes belong in `app.py`. Follow the existing minimal structure: import plotted objects from `plotly.express` and show with `st.*` functions.

6) Integration points & gotchas
- Local file paths: `dataset.py` uses a relative path `'dados/vendas.json'`. When running from other CWDs, ensure the process root is the repository root.
- The JSON file may be small; handle missing/empty files defensively in `dataset.py` if you add features.

7) What to avoid
- Don’t add another global data loader; reuse `dataset.py`'s `df` export.
- Don’t change column names without updating every reference (Portuguese names are used across the app).

8) If you change behavior
- Update `dataset.py` to keep backwards compatibility: preserve `df` and existing parsed columns (especially `Data da Compra`).

9) Questions for the maintainer (ask the human if unclear)
- Should we add a `requirements.txt` or rely on `.venv`? 
- Are column name translations acceptable or should Portuguese names remain canonical?

If anything here is unclear or you want additional examples (new plots, caching patterns, or production deployment notes), tell me which area to expand.
