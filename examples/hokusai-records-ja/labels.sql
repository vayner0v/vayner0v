-- SQLite で実行。3枚の表示ラベルを、競売結果1件と照合する。
CREATE TEMP TABLE catalogue (
    source TEXT NOT NULL,
    record_id TEXT NOT NULL,
    title TEXT NOT NULL,
    PRIMARY KEY (source, record_id)
);

CREATE TEMP TABLE sales (
    source TEXT NOT NULL,
    record_id TEXT NOT NULL,
    title TEXT NOT NULL,
    price_realised_usd INTEGER NOT NULL,
    PRIMARY KEY (source, record_id)
);

-- 題名は比較のために表記をそろえた。番号はそれぞれの資料に従う。
INSERT INTO catalogue (source, record_id, title) VALUES
    ('Met', 'JP1847', '神奈川沖浪裏'),
    ('TNM', 'A-10569-685', '神奈川沖浪裏'),
    ('Christie''s', '21618/122', '神奈川沖浪裏');

INSERT INTO sales (source, record_id, title, price_realised_usd)
VALUES ('Christie''s', '21618/122', '神奈川沖浪裏', 2760000);

-- 問1：題名だけで結ぶと、どのラベルに金額が付くか。
SELECT c.source, c.record_id, s.price_realised_usd AS title_match_usd
FROM catalogue AS c
LEFT JOIN sales AS s ON c.title = s.title
ORDER BY c.source, c.record_id;

-- 問2：競売結果が指すレコードにだけ金額を付ける。
SELECT c.source, c.record_id, s.price_realised_usd AS record_match_usd
FROM catalogue AS c
LEFT JOIN sales AS s ON c.source = s.source AND c.record_id = s.record_id
ORDER BY c.source, c.record_id;
