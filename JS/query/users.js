import { pool } from '../db/db.js';

// Ejecuta una consulta SQL usando el pool de PostgreSQL
// pool.query devuelve un objeto con varias propiedades, entre ellas 'rows'
export async function getUsers() {
  const { rows } = await pool.query(`
    SELECT id, name, email, pdf_password
    FROM users
  `);

  return rows;
}
