-- MySQL-style trend query feeding the paginated report pack (simulated schema)
SELECT programme, term, enrolment, collection_pct, retention_pct,
       enrolment - LAG(enrolment) OVER (PARTITION BY programme ORDER BY term) AS enrolment_change
FROM programme_term_kpi
ORDER BY programme, term;
