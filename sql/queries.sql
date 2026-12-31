-- 1. Ile wpisów wpadło dla każdej reguły audytu
SELECT
    rule_code,
    severity,
    COUNT(*) AS issues_count
FROM data_quality_issues
GROUP BY rule_code, severity
ORDER BY issues_count DESC;

-- 2. Rozkład błędów wg poziomu ważności (ERROR / WARNING / INFO)
SELECT
    severity,
    COUNT(*) AS total_issues,
    COUNT(DISTINCT app_id) AS affected_apps
FROM data_quality_issues
GROUP BY severity
ORDER BY total_issues DESC;

-- 3. Gry (AppID) z największą liczbą zgłoszonych problemów
SELECT
    app_id,
    COUNT(*) AS issues_count
FROM data_quality_issues
GROUP BY app_id
ORDER BY issues_count DESC
LIMIT 15;

-- 4. Podgląd konkretnych problemów dla wybranej kolumny
SELECT
    app_id,
    rule_code,
    severity,
    column_name,
    details
FROM data_quality_issues
WHERE column_name = 'Price'
LIMIT 20;