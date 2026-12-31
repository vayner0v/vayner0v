-- 獨立練習：在新的 SQLite 記憶體資料庫中執行。代碼與地點均為虛構。
-- 每次傳送的都是異動清單。同一個代碼的版號由合作單位指派，愈新愈大。
CREATE TEMP TABLE incoming (
    entry_id TEXT NOT NULL,
    revision INTEGER NOT NULL CHECK (typeof(revision) = 'integer' AND revision > 0),
    action TEXT NOT NULL CHECK (action IN ('publish', 'withdraw')),
    pickup_place TEXT,
    CHECK ((action = 'withdraw' AND pickup_place IS NULL)
        OR (action = 'publish' AND pickup_place IS NOT NULL))
);

CREATE TEMP TABLE latest (
    entry_id TEXT PRIMARY KEY NOT NULL,
    revision INTEGER NOT NULL,
    action TEXT NOT NULL,
    pickup_place TEXT
);

-- 每收到一筆就比較版號；即使是撤下，也保留代碼與版號供下次比較。
CREATE TEMP TRIGGER apply_change AFTER INSERT ON incoming
BEGIN
    INSERT INTO latest (entry_id, revision, action, pickup_place)
    VALUES (NEW.entry_id, NEW.revision, NEW.action, NEW.pickup_place)
    ON CONFLICT (entry_id) DO UPDATE SET
        revision = excluded.revision,
        action = excluded.action,
        pickup_place = excluded.pickup_place
    WHERE excluded.revision > latest.revision;
END;

CREATE TEMP VIEW public_directory AS
SELECT entry_id, pickup_place FROM latest WHERE action = 'publish';

INSERT INTO incoming VALUES
    ('A01', 1, 'publish', '北門'),
    ('A02', 1, 'publish', '服務台');
SELECT '原始名錄' AS stage, entry_id, pickup_place
FROM public_directory ORDER BY entry_id;

-- 本次只有 A01 異動。A02 繼續開放。
INSERT INTO incoming VALUES ('A01', 2, 'withdraw', NULL);
SELECT '撤下 A01 後' AS stage, entry_id, pickup_place
FROM public_directory ORDER BY entry_id;

-- 舊檔延遲送達。看看讀者畫面和編輯留存的版號。
INSERT INTO incoming VALUES ('A01', 1, 'publish', '北門');
SELECT '舊檔重送後' AS stage, entry_id, pickup_place
FROM public_directory ORDER BY entry_id;
SELECT '編輯核對' AS stage, entry_id, revision, action
FROM latest ORDER BY entry_id;

-- 第 3 版才重新開放。重送相同的第 3 版也只會顯示一筆。
INSERT INTO incoming VALUES
    ('A01', 3, 'publish', '東側櫃台'),
    ('A01', 3, 'publish', '東側櫃台');
SELECT '重新開放後' AS stage, entry_id, pickup_place
FROM public_directory ORDER BY entry_id;
