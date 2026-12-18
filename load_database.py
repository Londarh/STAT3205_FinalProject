import sqlite3
import pandas as pd
import os

files = pd.read_csv("data_files.csv")["filename"]
details_lst = []
fatalities_lst = []
locations_lst = []

for name in files:
    data = pd.read_csv(f"data/raw/{name}")
    data.columns = data.columns.str.lower()
    if "_details-" in name:
        details_lst.append(data)
    elif "_fatalities-" in name:
        fatalities_lst.append(data)
    elif "_locations-" in name:
        locations_lst.append(data)

details = pd.concat(details_lst, ignore_index=True)
fatalities = pd.concat(fatalities_lst, ignore_index=True)
locations = pd.concat(locations_lst, ignore_index=True)

conversion = {"K": 1000, "M": 10**6, "B": 10**9}

for col in ["damage_property", "damage_crops"]:
    amount = details[col]
    letter = amount.str[-1]
    num = amount.str[:-1].astype(float)
    multiplier = letter.map(conversion)
    details[col] = num * multiplier

for col in ["begin_date_time", "end_date_time"]:
    details[col] = pd.to_datetime(details[col], format="%d-%b-%y %H:%M:%S")

hours = details["cz_timezone"].str.extract(r"([+-]?\d+)$")[0]
details["utc_offset_minutes"] = hours.astype(int) * 60

water = ['LAKE MICHIGAN', 'GULF OF MEXICO', 'ATLANTIC SOUTH', 'ATLANTIC NORTH', 'E PACIFIC',
         'LAKE SUPERIOR', 'LAKE HURON', 'LAKE ERIE', 'ST LAWRENCE R', 'GULF OF ALASKA',
         'LAKE ST CLAIR', 'LAKE ONTARIO', 'GUAM WATERS', 'HAWAII WATERS']
territories = ["AMERICAN SAMOA", "GUAM", "PUERTO RICO", "VIRGIN ISLANDS"]
areas = details[["state"]].drop_duplicates().copy()
areas["area_type"] = "state"
areas.loc[areas["state"].isin(water), "area_type"] = "water"
areas.loc[areas["state"].isin(territories), "area_type"] = "territory"

episodes = details[["episode_id", "episode_narrative"]].drop_duplicates("episode_id")
events = details[[
    "event_id", "episode_id", "state", "event_type",
    "begin_date_time", "end_date_time", "cz_timezone", "utc_offset_minutes",
    "injuries_direct", "injuries_indirect", "deaths_direct", "deaths_indirect",
    "damage_property", "damage_crops"]]

fatalities = fatalities[["fatality_id", "event_id", "fatality_type"]]
locations = locations[["event_id", "location_index", "latitude", "longitude"]]
locations = locations[locations["event_id"].isin(events["event_id"])]

con = sqlite3.connect("storm_data.db")
cur = con.cursor()

with open("schema.sql") as file:
    for statement in file.read().split(";"):
        if statement.strip():
            cur.execute(statement)

episodes.to_sql("episodes", con, if_exists="append", index=False)
areas.to_sql("reporting_areas", con, if_exists="append", index=False)
events.to_sql("events", con, if_exists="append", index=False)
fatalities.to_sql("fatalities", con, if_exists="append", index=False)
locations.to_sql("locations", con, if_exists="append", index=False)

cur.execute("SELECT COUNT(*) FROM events")
assert cur.fetchone()[0] == len(details), "Amount of events do not match"

cur.execute("""
    SELECT COUNT(*) FROM fatalities
    WHERE event_id NOT IN (SELECT event_id FROM events)""")
assert cur.fetchone()[0] == 0, "Some fatalities do not have matching event"

cur.execute("SELECT COUNT(*) FROM events WHERE damage_property < 0 OR damage_crops < 0")
assert cur.fetchone()[0] == 0, "Negative property or crops damage"

cur.execute("SELECT COUNT(*) FROM events WHERE end_date_time < begin_date_time")
assert cur.fetchone()[0] == 0, "Begin date is larger than the end date"

cur.execute("SELECT COUNT(*) FROM events WHERE injuries_direct < 0 OR injuries_indirect < 0")
assert cur.fetchone()[0] == 0, "Negative injuries number"

con.close()
