-- MySQL-style KPI queries behind the Power BI model (simulated schema)
SELECT institution_id, programme, term,
       SUM(fee_collected) / SUM(fee_billed) * 100 AS collection_pct,
       SUM(fee_billed - fee_collected) AS overdue_amount
FROM fact_student_term
GROUP BY institution_id, programme, term;

SELECT institution_id,
       SUM(fee_collected) / SUM(fee_billed) * 100 AS collection_pct
FROM fact_student_term
GROUP BY institution_id
ORDER BY collection_pct ASC
LIMIT 6;  -- bottom-quartile institutions driving overdue concentration
