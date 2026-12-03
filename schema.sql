CREATE DATABASE IF NOT EXISTS vivero_semillas
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE vivero_semillas;

CREATE TABLE IF NOT EXISTS lotes_semillas (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nombre_cultivo VARCHAR(100) NOT NULL,
  area_m2 DECIMAL(10, 2) NOT NULL,
  descripcion VARCHAR(255) NOT NULL DEFAULT '',
  cantidad_semillas INT NOT NULL,
  creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
