"""
Final assignment: Analyzing Historical Stock/Revenue Data and Building a Dashboard

Questions 1-6 in one file. In Jupyter, paste each section into its own cell
so the last line of each cell (head/tail/make_graph) displays its result.

Needs: yfinance, pandas, requests, beautifulsoup4, lxml, plotly
"""

import pandas as pd
import requests
import yfinance as yf
from bs4 import BeautifulSoup
import plotly.graph_objects as go
from plotly.subplots import make_subplots

TESLA_URL = (
    "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/"
    "IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/revenue.htm"
)
GME_URL = (
    "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/"
    "IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/stock.html"
)


# ---------------------------------------------------------------------------
# Question 1: Use yfinance to extract Tesla stock data
# ---------------------------------------------------------------------------
tesla = yf.Ticker("TSLA")
tesla_data = tesla.history(period="max")
tesla_data.reset_index(inplace=True)
print("Question 1: tesla_data.head()")
print(tesla_data.head())


# ---------------------------------------------------------------------------
# Question 2: Use webscraping to extract Tesla revenue data
# ---------------------------------------------------------------------------
html_data = requests.get(TESLA_URL).text
soup = BeautifulSoup(html_data, "html.parser")

tesla_revenue = pd.DataFrame(columns=["Date", "Revenue"])
for table in soup.find_all("table"):
    if "Tesla Quarterly Revenue" in table.get_text():
        for row in table.find("tbody").find_all("tr"):
            cols = row.find_all("td")
            if len(cols) == 2:
                date = cols[0].text
                revenue = cols[1].text.replace("$", "").replace(",", "")
                tesla_revenue = pd.concat(
                    [tesla_revenue, pd.DataFrame({"Date": [date], "Revenue": [revenue]})],
                    ignore_index=True,
                )
        break

tesla_revenue.dropna(inplace=True)
tesla_revenue = tesla_revenue[tesla_revenue["Revenue"] != ""]
print("\nQuestion 2: tesla_revenue.tail()")
print(tesla_revenue.tail())


# ---------------------------------------------------------------------------
# Question 3: Use yfinance to extract GameStop stock data
# ---------------------------------------------------------------------------
gme = yf.Ticker("GME")
gme_data = gme.history(period="max")
gme_data.reset_index(inplace=True)
print("\nQuestion 3: gme_data.head()")
print(gme_data.head())


# ---------------------------------------------------------------------------
# Question 4: Use webscraping to extract GameStop revenue data
# ---------------------------------------------------------------------------
html_data_2 = requests.get(GME_URL).text
soup_2 = BeautifulSoup(html_data_2, "html.parser")

gme_revenue = pd.DataFrame(columns=["Date", "Revenue"])
for table in soup_2.find_all("table"):
    if "GameStop Quarterly Revenue" in table.get_text():
        for row in table.find("tbody").find_all("tr"):
            cols = row.find_all("td")
            if len(cols) == 2:
                date = cols[0].text
                revenue = cols[1].text.replace("$", "").replace(",", "")
                gme_revenue = pd.concat(
                    [gme_revenue, pd.DataFrame({"Date": [date], "Revenue": [revenue]})],
                    ignore_index=True,
                )
        break

gme_revenue.dropna(inplace=True)
gme_revenue = gme_revenue[gme_revenue["Revenue"] != ""]
print("\nQuestion 4: gme_revenue.tail()")
print(gme_revenue.tail())


# ---------------------------------------------------------------------------
# make_graph helper (used by Questions 5 and 6)
# ---------------------------------------------------------------------------
def make_graph(stock_data, revenue_data, stock):
    stock_data_specific = stock_data[
        pd.to_datetime(stock_data["Date"]).dt.tz_localize(None) <= "2021-06-14"
    ]
    revenue_data_specific = revenue_data[
        pd.to_datetime(revenue_data["Date"]) <= "2021-06-14"
    ]

    fig = make_subplots(
        rows=2,
        cols=1,
        shared_xaxes=True,
        subplot_titles=("Historical Share Price", "Historical Revenue"),
        vertical_spacing=0.3,
    )
    fig.add_trace(
        go.Scatter(
            x=pd.to_datetime(stock_data_specific["Date"]),
            y=stock_data_specific["Close"].astype("float"),
            name="Share Price",
        ),
        row=1,
        col=1,
    )
    fig.add_trace(
        go.Scatter(
            x=pd.to_datetime(revenue_data_specific["Date"]),
            y=revenue_data_specific["Revenue"].astype("float"),
            name="Revenue",
        ),
        row=2,
        col=1,
    )
    fig.update_xaxes(title_text="Date", row=1, col=1)
    fig.update_xaxes(title_text="Date", row=2, col=1)
    fig.update_yaxes(title_text="Price ($US)", row=1, col=1)
    fig.update_yaxes(title_text="Revenue ($US Millions)", row=2, col=1)
    fig.update_layout(
        showlegend=False,
        height=900,
        title=stock,
        xaxis_rangeslider_visible=True,
    )
    fig.show()


# ---------------------------------------------------------------------------
# Question 5: Plot Tesla stock graph
# ---------------------------------------------------------------------------
make_graph(tesla_data, tesla_revenue, "Tesla")


# ---------------------------------------------------------------------------
# Question 6: Plot GameStop stock graph
# ---------------------------------------------------------------------------
make_graph(gme_data, gme_revenue, "GameStop")
