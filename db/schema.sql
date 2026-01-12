CREATE TABLE clients (
  id INTEGER PRIMARY KEY,
  client_name TEXT,
  company_name TEXT,
  city TEXT,
  contact_person TEXT,
  phone TEXT,
  email TEXT
);

CREATE TABLE cases (
  id INTEGER PRIMARY KEY,
  client_id INTEGER,
  invoice_number TEXT,
  invoice_amount REAL,
  invoice_date DATE,
  due_date DATE,
  status TEXT,
  last_follow_up_notes TEXT,
  FOREIGN KEY(client_id) REFERENCES clients(id)
);
