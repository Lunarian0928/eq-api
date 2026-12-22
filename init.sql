CREATE TABLE IF NOT EXISTS equipment(id serial PRIMARY KEY, name text, status text);
INSERT INTO equipment(name, status) VALUES ('HPLC', 'available'),('GC-MS', 'in_use');
