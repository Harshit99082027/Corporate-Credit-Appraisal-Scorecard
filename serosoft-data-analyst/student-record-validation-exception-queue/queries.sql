-- MySQL-style validation rules run before dashboard refresh (simulated schema)
SELECT student_id, 'duplicate_student_id' AS rule
FROM dim_student GROUP BY student_id HAVING COUNT(*) > 1;

SELECT s.student_id, 'orphan_institution_id' AS rule
FROM dim_student s LEFT JOIN dim_institution i
  ON s.institution_id = i.institution_id
WHERE i.institution_id IS NULL;

SELECT student_id, 'fee_mismatch' AS rule
FROM fact_student_term
WHERE ABS(fee_billed - fee_collected - fee_outstanding) > 1;
