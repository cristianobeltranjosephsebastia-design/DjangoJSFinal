import pkg from 'pg';
import dotenv from 'dotenv';
dotenv.config();
// Pool permite manejar un conjunto de conexiones a la base de datos
const { Pool } = pkg;

// Crea y exporta una instancia de Pool para reutilizar la conexión en todo el proyecto
export const pool = new Pool({
  host: process.env.DB_HOST,
  user: process.env.DB_USER,
  password: process.env.DB_PASSWORD,
  database: process.env.DB_NAME,
  port: process.env.DB_PORT
});
