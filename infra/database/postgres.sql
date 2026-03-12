-- MVP schema for Postgres (development only)

CREATE TABLE IF NOT EXISTS incidents (
    id TEXT PRIMARY KEY,
    datetime TIMESTAMP NOT NULL,
    latitude DOUBLE PRECISION,
    longitude DOUBLE PRECISION,
    category TEXT,
    description TEXT,
    source TEXT
);

CREATE INDEX IF NOT EXISTS idx_incidents_datetime ON incidents (datetime);
CREATE INDEX IF NOT EXISTS idx_incidents_category ON incidents (category);
CREATE INDEX IF NOT EXISTS idx_incidents_lat_lon ON incidents (latitude, longitude);

CREATE TABLE IF NOT EXISTS locations (
    id TEXT PRIMARY KEY,
    name TEXT,
    region TEXT,
    latitude DOUBLE PRECISION,
    longitude DOUBLE PRECISION
);

CREATE INDEX IF NOT EXISTS idx_locations_region ON locations (region);
CREATE INDEX IF NOT EXISTS idx_locations_lat_lon ON locations (latitude, longitude);

-- TODO: add PostGIS when spatial queries are needed.
