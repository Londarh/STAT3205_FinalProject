-- what are the top 10 events that dealt the most crop damage?
SELECT event_type, SUM(damage_crops) AS crop_total
FROM events
GROUP BY event_type
ORDER BY crop_total DESC
LIMIT 10;


-- what are the top 10 events that dealt the most property damage?
SELECT event_type, SUM(damage_property) AS property_total
FROM events
GROUP BY event_type
ORDER BY property_total DESC
LIMIT 10;


-- how many events of tornado and flash floods were reported?
SELECT event_type, COUNT(*) AS reports
FROM events
WHERE event_type IN ('Tornado', 'Flash Flood')
GROUP BY event_type;


-- what is the breakdown of event counts by each type of area?
SELECT a.area_type, COUNT(*) AS reports
FROM events e
JOIN reporting_areas a ON e.state = a.state
GROUP BY a.area_type;


-- what are the top 10 event types with the most fatalities?
SELECT e.event_type, COUNT(*) AS deaths
FROM events e
JOIN fatalities f ON e.event_id = f.event_id
GROUP BY e.event_type
ORDER BY deaths DESC
LIMIT 10;


-- what is the event that had the largest crop damage?
SELECT event_id, state, event_type, damage_crops
FROM events
WHERE damage_crops = (SELECT MAX(damage_crops) FROM events);