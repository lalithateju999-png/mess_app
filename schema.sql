CREATE TABLE IF NOT EXISTS ratings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    day TEXT NOT NULL,
    meal TEXT NOT NULL CHECK (meal IN ('breakfast', 'lunch', 'dinner')),
    stars INTEGER NOT NULL CHECK (stars BETWEEN 1 AND 5),
    browser_id TEXT NOT NULL,
    UNIQUE (day, meal, browser_id)
);
