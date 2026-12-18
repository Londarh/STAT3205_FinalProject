PRAGMA foreign_keys = ON;

CREATE TABLE episodes (
    episode_id INTEGER PRIMARY KEY,
    episode_narrative TEXT
);

CREATE TABLE reporting_areas (
    state TEXT NOT NULL PRIMARY KEY,
    area_type TEXT NOT NULL
);

CREATE TABLE events (
    event_id INTEGER PRIMARY KEY,
    episode_id INTEGER NOT NULL REFERENCES episodes(episode_id),
    state TEXT NOT NULL REFERENCES reporting_areas(state),
    event_type TEXT NOT NULL,
    begin_date_time TEXT NOT NULL,
    end_date_time TEXT NOT NULL,
    cz_timezone TEXT NOT NULL,
    utc_offset_minutes INTEGER,
    injuries_direct INTEGER NOT NULL,
    injuries_indirect INTEGER NOT NULL,
    deaths_direct INTEGER NOT NULL,
    deaths_indirect INTEGER NOT NULL,
    damage_property REAL,
    damage_crops REAL
);

CREATE TABLE fatalities (
    fatality_id INTEGER PRIMARY KEY,
    event_id INTEGER NOT NULL REFERENCES events(event_id),
    fatality_type TEXT NOT NULL
);

CREATE TABLE locations (
    event_id INTEGER NOT NULL REFERENCES events(event_id),
    location_index INTEGER NOT NULL,
    latitude REAL,
    longitude REAL,
    PRIMARY KEY (event_id, location_index)
);
