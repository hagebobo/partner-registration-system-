-- Update the partners table to include partner name field
-- Run this in your Supabase SQL Editor

ALTER TABLE partners ADD COLUMN IF NOT EXISTS partner_name VARCHAR(255);

-- If you want to start fresh with the new structure, you can drop and recreate:
/*
DROP TABLE IF EXISTS partners CASCADE;

CREATE TABLE partners (
    id BIGSERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    partner_name VARCHAR(255),
    email VARCHAR(255) UNIQUE NOT NULL,
    phone VARCHAR(50),
    company VARCHAR(255),
    registration_count INTEGER DEFAULT 1,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_partners_email ON partners(email);
CREATE INDEX idx_partners_name ON partners(name);
*/
