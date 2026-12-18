import sqlite3
import pandas as pd

# take in an event type and output corresponding event_ids
def events_by_type(con, type):
    query = """
    SELECT event_id, state
    FROM events
    WHERE event_type = ?
    """
    return pd.read_sql(query, con, params=(type,))

con = sqlite3.connect("storm_data.db")

con.close()