import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

con = sqlite3.connect("storm_data.db")

# divide my mil to display more intuitive numbers
dmg = pd.read_sql("""
    SELECT event_type, SUM(damage_crops) / 1000000 AS crops,
           SUM(damage_property) / 1000000 AS prop
    FROM events
    GROUP BY event_type
""", con)
#table 1
dmg.to_csv("damage_crop_prop.csv")


storms = pd.read_sql("""
    SELECT event_type, begin_date_time
    FROM events
    WHERE event_type IN ('Tornado', 'Flash Flood')
""", con)

con.close()

dates = pd.to_datetime(storms['begin_date_time'])
storms['year'] = dates.dt.year
storms['month'] = dates.dt.month

counts = storms.groupby(['year', 'event_type', "month"]).size().reset_index(name="count_reports")
# print(counts)
top = counts.groupby(["year", "event_type"])["count_reports"].transform("max")
# print(top)
max_month_year = counts[counts["count_reports"] == top]
# print(max_month_year)
# table 2
max_month_year.to_csv("peak_months.csv")


crops_dmg = dmg.sort_values("crops", ascending=False).head(10)
prop_dmg = dmg.sort_values("prop", ascending=False).head(10)

#figure 1
fig, ax = plt.subplots(figsize=(9, 5))
ax.bar(crops_dmg["event_type"], crops_dmg["crops"], color='red')
ax.set_title("Top crop damage in 2020-2024 per event type")
ax.set_xlabel("Event")
ax.set_ylabel("Damage ($ millions) ")
plt.xticks(rotation=50)
plt.tight_layout()
fig.savefig("crops.png")

#figure 2
fig, ax = plt.subplots(figsize=(9, 5))
ax.bar(prop_dmg["event_type"], prop_dmg["prop"], color='red')
ax.set_title("Top property damage in 2020-2024 per event type")
ax.set_xlabel("Event")
ax.set_ylabel("Damage ($ millions)")
plt.xticks(rotation=50)
plt.tight_layout()
fig.savefig("property.png")

#figure 3
fig, ax = plt.subplots(figsize=(9, 5))
for event, data in storms.groupby("event_type"):
    per_month = data.groupby("month").size()
    ax.plot(per_month.index, per_month.values, label=event)

ax.set_title("How many tornado and flash flood reported per month in 2020-2024 (combined)")
ax.set_xlabel("Month")
ax.set_ylabel("Reports")
ax.set_xticks(range(1, 13))
ax.legend()
plt.tight_layout()
fig.savefig("monthly.png")

