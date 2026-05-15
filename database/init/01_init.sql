CREATE TABLE IF NOT EXISTS volunteers (
  id SERIAL PRIMARY KEY,
  name VARCHAR(120) NOT NULL
);

CREATE TABLE IF NOT EXISTS volunteer_assignments (
  id SERIAL PRIMARY KEY,
  volunteer_id INTEGER NOT NULL REFERENCES volunteers(id) ON DELETE CASCADE,
  company_name VARCHAR(180) NOT NULL,
  status VARCHAR(30) NOT NULL DEFAULT 'Not Contacted',
  contact_date DATE NULL,
  response_status VARCHAR(60) NOT NULL DEFAULT 'Pending'
);
