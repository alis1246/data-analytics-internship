select * from api_users;

SELECT COUNT(*)
FROM pipeline_posts;

SELECT *
FROM pipeline_posts
ORDER BY id
LIMIT 10;

SELECT id, COUNT(*)
FROM pipeline_posts
GROUP BY id
HAVING COUNT(*) > 1;

SELECT * FROM pipeline_posts
WHERE id IS NULL OR user_id IS NULL OR title IS NULL OR body IS NULL;