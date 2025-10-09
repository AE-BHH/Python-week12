import pandas as pd
import plotly.express as px
import plotly.data as pldata

df = pldata.wind(return_type="pandas")
# print(df.head(10))
# print(df.head(-10))


df["strength"] = df["strength"].str.replace(r"(\d+)-(\d+)", r"\1", regex=True)

df["strength"] = df["strength"].str.replace(r"(\d+)\+", r"\1", regex=True)
df["strength"] = df["strength"].astype(float)
print(df.head(10))
print(df.head(-10))

fig = px.scatter(
    df, x="strength", y="frequency", color="direction", hover_data=["frequency"]
)

fig.write_html("wind.html", auto_open=True)
