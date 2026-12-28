-- 离线编目练习。甲馆、乙馆分别代表两个不同的作者公钥。
-- 四行均为虚构的文章字段。时间单位为 Unix 秒，published_at 标签值是文本。
WITH revisions(kind, author_key, d, title, created_at, published_at) AS (
    VALUES
        (30023, '甲馆', 'opening-hours', '周六开馆时间', 1798459200, '1797843600'),
        (30023, '乙馆', 'opening-hours', '周六开馆时间',         1798279200, NULL),
        (30023, '甲馆', 'opening-hours', '冬季开馆时间',           1797843600, '1797843600'),
        (30023, '甲馆', 'winter-route',  '冬季参观路线',           1798376400, '1798376400')
),
ranked AS (
    SELECT *,
           row_number() OVER (
               PARTITION BY kind, author_key, d
               ORDER BY created_at DESC
           ) AS version_rank
    FROM revisions
)
SELECT author_key AS 作者,
       title AS 目录标题,
       COALESCE(datetime(published_at, 'unixepoch'), '未注明') AS 首发时间_UTC,
       datetime(created_at, 'unixepoch') AS 更新时间_UTC
FROM ranked
WHERE version_rank = 1
ORDER BY created_at DESC, author_key, d;
