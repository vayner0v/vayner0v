-- Run in an empty SQLite database: sqlite3 :memory: < drawing-revisions.sql
PRAGMA foreign_keys = ON;
BEGIN;

CREATE TABLE drawing_revision (
    request_id TEXT NOT NULL,
    revision_no INTEGER NOT NULL CHECK (revision_no > 0),
    receipt_key TEXT NOT NULL,
    part_no TEXT NOT NULL,
    file_ref TEXT NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    material TEXT NOT NULL,
    requested_date TEXT NOT NULL,
    PRIMARY KEY (request_id, revision_no),
    UNIQUE (request_id, receipt_key)
);

-- A retry uses the same key and the same business data. A reused key with
-- a different drawing or quantity is an input error.
CREATE TRIGGER check_replayed_receipt
BEFORE INSERT ON drawing_revision
WHEN EXISTS (
    SELECT 1 FROM drawing_revision
    WHERE request_id = NEW.request_id AND receipt_key = NEW.receipt_key
)
BEGIN
    SELECT RAISE(ABORT, 'receipt key reused with different data')
    FROM drawing_revision
    WHERE request_id = NEW.request_id AND receipt_key = NEW.receipt_key
      AND (revision_no, part_no, file_ref, quantity, material, requested_date)
       <> (NEW.revision_no, NEW.part_no, NEW.file_ref, NEW.quantity,
           NEW.material, NEW.requested_date);
    SELECT RAISE(IGNORE);
END;

CREATE TABLE quote (
    quote_id TEXT PRIMARY KEY NOT NULL,
    request_id TEXT NOT NULL,
    quoted_revision INTEGER NOT NULL,
    FOREIGN KEY (request_id, quoted_revision)
        REFERENCES drawing_revision (request_id, revision_no)
);

-- First drawing and the quote prepared against it.
INSERT INTO drawing_revision VALUES
    ('RFQ-204', 1, 'send-01', 'BR-17', 'drawing-A', 100, 'SUS304', '2027-02-10');
INSERT INTO quote VALUES ('Q-17', 'RFQ-204', 1);

-- A real revision changes both the drawing and the quantity.
INSERT INTO drawing_revision VALUES
    ('RFQ-204', 2, 'send-02', 'BR-17', 'drawing-B', 120, 'SUS304', '2027-02-10');

-- The original submission arrives again after revision 2.
INSERT INTO drawing_revision VALUES
    ('RFQ-204', 1, 'send-01', 'BR-17', 'drawing-A', 100, 'SUS304', '2027-02-10');

-- Another customer inquiry can have the same part number and receipt key.
INSERT INTO drawing_revision VALUES
    ('RFQ-205', 1, 'send-01', 'BR-17', 'drawing-C', 60, 'SUS304', '2027-03-05');
INSERT INTO quote VALUES ('Q-18', 'RFQ-205', 1);
COMMIT;

-- Compare each quote to the latest revision of its own request.
WITH latest AS (
    SELECT request_id, MAX(revision_no) AS revision_no, COUNT(*) AS revision_count
    FROM drawing_revision
    GROUP BY request_id
)
SELECT q.quote_id, q.request_id, quoted.file_ref AS quoted_drawing,
       quoted.quantity AS quoted_qty, current.file_ref AS latest_drawing,
       current.quantity AS latest_qty, latest.revision_count,
       CASE WHEN q.quoted_revision = latest.revision_no THEN 'current'
            ELSE 'review' END AS quote_status
FROM quote AS q
JOIN drawing_revision AS quoted
  ON quoted.request_id = q.request_id AND quoted.revision_no = q.quoted_revision
JOIN latest ON latest.request_id = q.request_id
JOIN drawing_revision AS current
  ON current.request_id = q.request_id AND current.revision_no = latest.revision_no
ORDER BY q.quote_id;
