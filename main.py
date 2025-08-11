import pandas as pd
import numpy as np
from dash import Dash, dcc, html
import plotly.express as px
import plotly.graph_objects as go
import warnings
import dash_bootstrap_components as dbc


warnings.filterwarnings("ignore")


df = pd.read_csv("train.csv")
df.drop(["Order ID", "Customer ID", "Country", "City", "Postal Code", "Product ID", "Sub-Category"], axis=1, inplace=True)


df["sales_skewed"] = np.log1p(df["Sales"])


df["Order Date"] = pd.to_datetime(df["Order Date"], format="%d/%m/%Y")
df["Ship Date"] = pd.to_datetime(df["Ship Date"], format="%d/%m/%Y")
df.set_index("Order Date", inplace=True)
df.sort_index(inplace=True)

df["Season"] = df.index.month.map(lambda m: "Winter" if m in [12, 1, 2]
                                  else "Spring" if m in [3, 4, 5]
                                  else "Summer" if m in [6, 7, 8]
                                  else "Fall")


state_vs_sales = df.groupby("State")["Sales"].sum().sort_values(ascending=False)
region_vs_sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
custname_vs_sales = df.groupby("Customer Name")["Sales"].sum().sort_values(ascending=False).head(10)
segment_vs_sales = df.groupby("Segment")["Sales"].sum().sort_values(ascending=False)
shipmode_vs_sales = df.groupby("Ship Mode")["Sales"].sum().sort_values(ascending=False)
prodname_vs_sales = df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(10)
season_vs_sales = df.groupby("Season")["Sales"].sum().sort_values(ascending=False)
orderdate_vs_sales = df.groupby("Order Date")["Sales"].sum()


n = 10
sales = orderdate_vs_sales.values.tolist()
ma_forecast = []
for _ in range(7):
    ma_value = np.mean(sales[-n:])
    ma_forecast.append(ma_value)
    sales.append(ma_value)


weights = np.array([0.194, 0.155, 0.124, 0.099, 0.079, 0.063, 0.051, 0.041, 0.033, 0.027])
n = len(weights)
wma_forecast = []
for _ in range(7):
    wma_value = np.dot(sales[-n:], weights) / weights.sum()
    wma_forecast.append(wma_value)
    sales.append(wma_value)


future_dates = pd.date_range(orderdate_vs_sales.index[-1] + pd.Timedelta(days=1), periods=7)
forecast_df = pd.DataFrame({
    "Date": future_dates,
    "Moving Average": ma_forecast,
    "Weighted Moving Average": wma_forecast
})


app = Dash(__name__, external_stylesheets=[dbc.themes.FLATLY])  # Light mode by default
server = app.server
app.title = "Sales Dashboard"

app.layout = html.Div([
    html.H1("Sales Dashboard", id="dashboard-title"),

    dcc.Tabs(id="tabs-container", children=[
        dcc.Tab(label="State & Region", children=[
            dbc.Card(dcc.Graph(figure=px.bar(x=state_vs_sales.index, y=state_vs_sales.values,
                                             labels={"x": "State", "y": "Sales"},
                                             title="Sales by State")), className="dash-graph"),
            dbc.Card(dcc.Graph(figure=px.bar(x=region_vs_sales.index, y=region_vs_sales.values,
                                             labels={"x": "Region", "y": "Sales"},
                                             title="Sales by Region")), className="dash-graph")
        ]),

        dcc.Tab(label="Customers & Segments", children=[
            dbc.Card(dcc.Graph(figure=px.bar(x=custname_vs_sales.index, y=custname_vs_sales.values,
                                             labels={"x": "Customer Name", "y": "Sales"},
                                             title="Top 10 Customers")), className="dash-graph"),
            dbc.Card(dcc.Graph(figure=px.bar(x=segment_vs_sales.index, y=segment_vs_sales.values,
                                             labels={"x": "Segment", "y": "Sales"},
                                             title="Sales by Segment")), className="dash-graph")
        ]),

        dcc.Tab(label="Shipping & Products", children=[
            dbc.Card(dcc.Graph(figure=px.pie(values=shipmode_vs_sales.values, names=shipmode_vs_sales.index,
                                             title="Sales by Ship Mode")), className="dash-graph"),
            dbc.Card(dcc.Graph(figure=px.bar(x=prodname_vs_sales.index, y=prodname_vs_sales.values,
                                             labels={"x": "Product Name", "y": "Sales"},
                                             title="Top 10 Products")), className="dash-graph")
        ]),

        dcc.Tab(label="Seasonal Sales", children=[
            dbc.Card(dcc.Graph(figure=px.pie(values=season_vs_sales.values, names=season_vs_sales.index,
                                             title="Sales by Season")), className="dash-graph")
        ]),

        dcc.Tab(label="Categorical Sales", children=[
            dbc.Card(
                dcc.Graph(
                    figure=px.pie(
                        df.groupby('Category')['Sales'].sum().reset_index(),
                        names='Category',
                        values='Sales',
                        title="Sales Distribution by Category",
                        color_discrete_sequence=px.colors.qualitative.Pastel,
                        hole=0.3
                    )
                )
            )
        ]),

        dcc.Tab(label="Forecasting", children=[
            dbc.Card(dcc.Graph(
                figure=go.Figure()
                    .add_trace(go.Scatter(x=orderdate_vs_sales.index, y=orderdate_vs_sales.values,
                                          mode="lines", name="Historical Sales"))
                    .add_trace(go.Scatter(x=forecast_df["Date"], y=forecast_df["Moving Average"],
                                          mode="lines+markers", name="Moving Avg Forecast"))
                    .add_trace(go.Scatter(x=forecast_df["Date"], y=forecast_df["Weighted Moving Average"],
                                          mode="lines+markers", name="Weighted MA Forecast"))
                    .update_layout(title="7-Day Sales Forecast",
                                   xaxis_title="Date", yaxis_title="Sales")
            ), className="dash-graph")
        ])
    ])
])


if __name__ == "__main__":
    app.run(debug=True)
