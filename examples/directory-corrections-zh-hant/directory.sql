-- 社區物資名錄練習。請在新的 SQLite 記憶體資料庫中執行。
-- 三個代碼和所有地點均為虛構。資料來源的代碼跨批次保持不變。
CREATE TEMP TABLE source_entry (
    entry_id TEXT PRIMARY KEY NOT NULL,
    pickup_place TEXT NOT NULL
);

CREATE TEMP TABLE place_correction (
    entry_id TEXT PRIMARY KEY NOT NULL,
    pickup_place TEXT NOT NULL
);

CREATE TEMP VIEW directory AS
SELECT s.entry_id,
       s.pickup_place AS source_place,
       CASE WHEN c.entry_id IS NULL THEN s.pickup_place
            ELSE c.pickup_place END AS display_place
FROM source_entry AS s
LEFT JOIN place_correction AS c ON c.entry_id = s.entry_id;

-- 第一批資料。編輯隨後確認 A01 改到北門，A02 暫時撤下地點。
INSERT INTO source_entry (entry_id, pickup_place)
VALUES ('A01', '東門'), ('A02', '一樓'), ('A03', '服務台');

INSERT INTO place_correction (entry_id, pickup_place)
VALUES ('A01', '北門'), ('A02', '');

SELECT '更正後' AS stage, entry_id, source_place, display_place
FROM directory ORDER BY entry_id;

-- 第二批資料按代碼更新來源表。編輯更正保存在另一張表。
INSERT INTO source_entry (entry_id, pickup_place)
VALUES ('A01', '西門'), ('A02', '中庭'), ('A03', '二樓')
ON CONFLICT(entry_id) DO UPDATE SET pickup_place = excluded.pickup_place;

SELECT '再匯入後' AS stage, entry_id, source_place, display_place
FROM directory ORDER BY entry_id;

-- 編輯確認 A01 現在可以採用來源值，只撤銷 A01 的更正。
DELETE FROM place_correction WHERE entry_id = 'A01';

SELECT '撤銷一筆更正後' AS stage, entry_id, source_place, display_place
FROM directory ORDER BY entry_id;
