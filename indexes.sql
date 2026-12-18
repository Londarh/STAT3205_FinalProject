EXPLAIN QUERY PLAN
SELECT * FROM events WHERE event_type = 'Tornado';

CREATE INDEX idx_events_type ON events(event_type);
CREATE INDEX idx_events_state ON events(state);

EXPLAIN QUERY PLAN
SELECT * FROM events WHERE event_type = 'Tornado';