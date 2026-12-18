# STAT3205 Final Project

For the final project I will load the data from NOAA Storm Events and put it into SQLite database and then use queries to investigate seasonal event and death patterns. 
[The data page link](https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/)

## Setting up Python environment

I will be using 3.12 version of Python. To set up the local environment, run the following lines from the root of the repo:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Download the datasets

Run from the root of the repo the download script:

```bash
python download.py
```

After the execution of the script, the fatalities, locations, and details for years 2020-2024 would be downloaded to the folder `data/raw`. The first run also creates the new `data_files.csv` file which contains all the names of the downloaded files.

## Build the database

After we downloaded the data, now we can actually build the database. Again, from the 
root of the repo run:

```bash
python load_database.py
```

This python script takes the `schema.sql` and uses it to create actual database, named `storm_data.db`. The database contains 2020-2024 data in it. If you decide to rerun the script, delete the existing `storm_data.db` from the folder.

I applied changes from part 4 of the final project instructions document:
+ `damage_property` and `damage_crops` are converted to dollars
+ `begin_date_time` and `end_date_time` are now in a proper, sortable format like "2023-10-25 02:30:00".
+ Created a new column `utc_offset_minutes` that means offset from UTC in minutes, basically fixed `cz_timezone` column.
+ Now `state` columns correctly distinguishes between states, territories and waters.
+ We also remove `location` rows where corresponding `evend_id` is not present in our data.

## SQL queries to the database 

The `queries.sql` file contains 6 sql queries with the corresponding questions they answer. To run it type this from the repo root:

```bash
cat queries.sql | sqlite3 storm_data.db
```

The `indexes.sql` create two indexes and saves the query plans. To run it type this:

```bash
cat indexes.sql | sqlite3 storm_data.db > index_plans.txt
```

You should run it only one time after you've built the database. 

The python file `question_6_lookup.py` has a function in it that lets users to look for events by their event types.

## Analysis

The analysis file is named `analysis.py` and you can run it with the following:

```bash
python analysis.py
```

