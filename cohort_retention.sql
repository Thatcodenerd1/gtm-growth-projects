-- Cohort Retention Analysis
-- Tracks % of users from each signup cohort still active at months 1-12.
-- Relevant to: PostHog, Mixpanel, Instally — retention is the core growth metric.
-- Tables: users(user_id, signup_date) | events(user_id, event_date, event_type)

WITH cohorts AS (
    SELECT user_id, DATE_TRUNC('month', signup_date) AS cohort_month FROM users
),
user_activity AS (
    SELECT user_id, DATE_TRUNC('month', event_date) AS active_month
    FROM events WHERE event_type IN ('session_start','feature_used','purchase')
    GROUP BY user_id, DATE_TRUNC('month', event_date)
),
cohort_activity AS (
    SELECT c.cohort_month, ua.active_month,
           COUNT(DISTINCT c.user_id) AS active_users,
           DATEDIFF('month', c.cohort_month, ua.active_month) AS months_since_signup
    FROM cohorts c JOIN user_activity ua ON c.user_id = ua.user_id
    GROUP BY c.cohort_month, ua.active_month
),
cohort_sizes AS (
    SELECT cohort_month, active_users AS cohort_size FROM cohort_activity WHERE months_since_signup = 0
)
SELECT ca.cohort_month, cs.cohort_size, ca.months_since_signup AS month_n,
       ca.active_users AS retained,
       ROUND(100.0 * ca.active_users / cs.cohort_size, 1) AS retention_pct
FROM cohort_activity ca JOIN cohort_sizes cs ON ca.cohort_month = cs.cohort_month
WHERE ca.months_since_signup <= 12
ORDER BY ca.cohort_month, ca.months_since_signup;
