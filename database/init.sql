
-- Campus Lost-and-Found
-- Database initialization script

CREATE TABLE IF NOT EXISTS reports (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    item_name VARCHAR(100) NOT NULL,

    description TEXT NOT NULL,

    category VARCHAR(50) NOT NULL,

    location VARCHAR(150) NOT NULL,

    report_type VARCHAR(5) NOT NULL
        CHECK (report_type IN ('Lost', 'Found')),

    image_key TEXT,

    created_at TIMESTAMPTZ NOT NULL
        DEFAULT CURRENT_TIMESTAMP
);
