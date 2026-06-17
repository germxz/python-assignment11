import plotly.express as px
import plotly.data as pldata

# Plotly's wind dataset
df = pldata.wind(return_type="pandas")

# show first and last 10 rows
print("First 10 rows:")
print(df.head(10))
print("\nLast 10 rows:")
print(df.tail(10))

# Clean: 'strength' comes as strings like '0-1', '6+' —  strip non-numeric
# characters with a regex, then convert the result to float.
df["strength"] = df["strength"].str.replace(r"[^0-9.]", "", regex=True)
df["strength"] = df["strength"].astype(float)

# Interactive scatter: strength vs. frequency, colored by direction
fig = px.scatter(
    df,
    x="strength",
    y="frequency",
    color="direction",
    title="Wind Strength vs. Frequency by Direction",
    labels={
        "strength": "Wind Strength",
        "frequency": "Frequency",
        "direction": "Direction",
    },
)

# Save to HTML
fig.write_html("wind.html")
print("\nSaved wind.html")

fig.show()  