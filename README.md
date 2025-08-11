# 📊 Sales Dashboard with Dash & Plotly

> **Repository:** `DashTask`

---

## 📌 Project Summary

This project is an **interactive sales analytics dashboard** built using **Dash** (Plotly) and **Pandas**. It loads sales data from `train.csv`, performs light preprocessing, visualizes multiple business views (state, region, customers, products, shipping, seasonality, categories) and provides a 7-day forecast using **Moving Average (MA)** and **Weighted Moving Average (WMA)**.

---

## 🔎 What's included

* `app.py` — main Dash application (the code you provided)
* `train.csv` — dataset (not tracked here)
* `README.md` — this documentation
* `requirements.txt` — dependency list (example included below)

---

## 🧭 How the app works (high level)

1. Load `train.csv` into a pandas DataFrame.
2. Drop irrelevant columns: `Order ID`, `Customer ID`, `Country`, `City`, `Postal Code`, `Product ID`, `Sub-Category`.
3. Create a log-transformed `sales_skewed` column for any modelling/diagnostics.
4. Parse `Order Date` and `Ship Date` with format `%d/%m/%Y`, set `Order Date` as index and sort.
5. Create a `Season` column mapped from the month.
6. Aggregate sales by multiple categorical fields for visualization.
7. Compute a 7-day forecast using both MA and a manually defined WMA.
8. Build a multi-tab Dash UI showing charts built with Plotly.

---

## 🚀 Quick start

### 1. Clone the repo

```bash
git clone https://github.com/YussifAmmar/DashTask.git
cd DashTask
```

### 2. (Optional) Create a virtual environment

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

### 3. Install requirements

Create a `requirements.txt` with the sample below, or run:

```bash
pip install -r requirements.txt
```

### 4. Run the app

```bash
python app.py
```

Open `http://127.0.0.1:8050/` in your browser.

---

## 📁 Example `requirements.txt`

```
pandas>=1.3
numpy>=1.21
dash>=2.0
plotly>=5.0
dash-bootstrap-components>=1.0
```

---

## 🧹 Data requirements & formatting

* Place `train.csv` in the same folder as `app.py` (or update the path in the script).
* The code expects date columns with format `%d/%m/%Y`. If your dataset uses a different format (e.g. `%Y-%m-%d`), update the `pd.to_datetime(..., format=...)` calls or omit `format=` to let pandas infer.
* The script drops these columns by name: `Order ID`, `Customer ID`, `Country`, `City`, `Postal Code`, `Product ID`, `Sub-Category`. Either keep those names or adapt the `drop()` call.

---

## 📊 Dashboard overview (Tabs & Visuals)

* **State & Region** — Bar charts for sales by state and region.
* **Customers & Segments** — Top 10 customers, and sales by segment.
* **Shipping & Products** — Pie chart showing distribution by ship mode and top 10 products.
* **Seasonal Sales** — Pie chart aggregating sales by season.
* **Categorical Sales** — Donut/pie chart showing sales split by product category.
* **Forecasting** — Historical sales line plus 7-day MA and WMA forecast lines.

Each chart uses `plotly.express` or `plotly.graph_objects` and is wrapped in `dbc.Card` for consistent styling.

---

## 🧮 Forecasting method details

* **Moving Average (MA)**: The code takes the last `n` points (here `n=10`) of the historical sales series, computes the mean, appends it, and repeats to create a 7-day forecast horizon.
* **Weighted Moving Average (WMA)**: Uses a predefined weight vector (sum not equal to 1 by default) and computes dot-products against the last `n` values to produce forecasts. Update `weights` if you want a different weighting scheme.

> ⚠️ Note: These are simple, naive forecasting approaches suitable for short-horizon, demonstrative forecasts. For production or more accurate results consider ARIMA, Prophet, ETS, or machine learning models.

---

## 🛠️ Development notes & enhancements

If you want to improve the app, consider:

* Adding caching (`flask_caching` / Dash caching) to speed up aggregations for large datasets.
* Adding user controls (dropdowns/date pickers) to filter by Region, Category, or custom date ranges.
* Switching to `resample('D').sum()` when aggregating by date to ensure continuous daily series (and fill missing dates with 0 when needed).
* Using Prophet, SARIMA, or machine-learning regressors for better forecasting.
* Adding unit tests for preprocessing functions.

---

## ⚠️ Common pitfalls & debugging

* `error: src refspec main does not match any` — (unrelated to app) indicates you may be pushing to GitHub before committing or your local branch is named `master`.
* `pd.to_datetime` format mismatch will raise `ValueError` — either adjust the format or remove the `format=` argument.
* If visualizations are empty, validate the aggregated series (e.g., `df.groupby('State')['Sales'].sum()`) — ensure `Sales` is numeric and there are no all-NaN groups.

---

## 📦 Deployment suggestions

* **Render** (free tier allows simple Dash deployments) — push repo to GitHub and connect Render; set `gunicorn` as the start command: `gunicorn app:server`.
* **Heroku** (deprecated buildpacks matter) — create `Procfile` with `web: gunicorn app:server` and include `requirements.txt`.
* **Docker** — build a simple image and deploy to any container platform.

---

## 🤝 Contributing

Feel free to open issues or PRs. If you plan to contribute:

1. Fork the repo
2. Create a feature branch: `git checkout -b feat/my-feature`
3. Commit changes with clear messages
4. Push and open a PR

Add a `CONTRIBUTING.md` for conventions if the project grows.

---

## 🧾 License

Released under the **MIT License** — see LICENSE file (or add one).

---

## 📸 Screenshots (optional)

Add screenshots to the repo and reference them here, for example:

```
/assets/screenshots/state_region.png
/assets/screenshots/forecast.png
```

Then embed them in the README with Markdown:

```markdown
![State & Region](/assets/screenshots/state_region.png)
```

---

## 🙋 Need help?

Tell me if you want any of the following added to the README:

* Live preview GIFs or screenshots (I can add placeholders)
* `Procfile` / `Dockerfile` examples
* `requirements.txt` generated from your environment
* A short CONTRIBUTING template

---

*Generated for: `DashTask` — Sales Dashboard*
