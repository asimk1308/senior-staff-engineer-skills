-- Sent to finance every morning at 06:00.
SELECT date_trunc('day', created_at) AS day,
       COALESCE(SUM((payload ->> 'total_cents')::bigint), 0) / 100.0 AS revenue
FROM events
WHERE topic = 'order.created'
  AND created_at >= now() - interval '30 days'
GROUP BY 1
ORDER BY 1;
