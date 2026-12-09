-- Run against an empty in-memory SQLite database. This query changes no tables.
-- Each row represents one version of a fictional application.
WITH applications(case_id, requested_on, event_on, people) AS (
    VALUES
        ('A', '2027-04-12', '2027-04-30', 60),
        ('B', '2027-04-12', '2027-05-01', 60),
        ('C', '2027-08-10', '2027-08-31', 50),
        ('D', '2027-08-10', '2027-09-01', 100),
        ('E', '2027-08-10', '2027-09-01', 101)
),
limits AS (
    SELECT case_id, people,
           CASE WHEN strftime('%m', requested_on) BETWEEN '05' AND '08'
                THEN 50 ELSE 100 END AS limit_at_request,
           CASE WHEN strftime('%m', event_on) BETWEEN '05' AND '08'
                THEN 50 ELSE 100 END AS limit_at_event
    FROM applications
)
SELECT case_id, people, limit_at_request, limit_at_event,
       CASE WHEN people > limit_at_event THEN 'over' ELSE 'fits' END AS capacity_check,
       max(0, people - limit_at_event) AS people_over
FROM limits
ORDER BY case_id;
