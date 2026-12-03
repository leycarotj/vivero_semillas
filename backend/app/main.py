
from fastapi import FastAPI, HTTPException, status
from app.db import obtener_conexion
from app.schemas import LoteCrear, LoteRespuesta

app = FastAPI(title="API Vivero - Lotes de Semillas", version="0.1.0")


@app.get("/api/lotes", response_model=list[LoteRespuesta])
def listar_lotes():
    conn = obtener_conexion()
    try:
        with conn.cursor() as cursor:
            cursor.execute( 
                "SELECT id, nombre_cultivo, area_m2, descripcion, cantidad_semillas "
                "FROM lotes_semillas ORDER BY id ASC"
                )
            filas = cursor.fetchall()
            return [
                {
                    "id": f["id"],
                    "nombre_cultivo": f["nombre_cultivo"],
                    "area_m2": float(f["area_m2"]),
                    "descripcion": f["descripcion"],
                    "cantidad_semillas": f["cantidad_semillas"],
                }
                for f in filas
            ]
    finally:
        conn.close()


@app.post("/api/lotes", response_model=LoteRespuesta, status_code=status.HTTP_201_CREATED)
def crear_lote(lote: LoteCrear):
    conn = obtener_conexion()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "INSERT INTO lotes_semillas (nombre_cultivo, area_m2, descripcion, cantidad_semillas) "
                "VALUES (%s, %s, %s, %s)",
                (lote.nombre_cultivo, lote.area_m2, lote.descripcion, lote.cantidad_semillas),
            )
            conn.commit()
            nuevo_id = cursor.lastrowid
            return {
                "id": nuevo_id,
                "nombre_cultivo": lote.nombre_cultivo,
                "area_m2": lote.area_m2,
                "descripcion": lote.descripcion,
                "cantidad_semillas": lote.cantidad_semillas,
            }
    finally:
        conn.close()


@app.delete("/api/lotes/{lote_id}", status_code=status.HTTP_200_OK)
def eliminar_lote(lote_id: int):
    conn = obtener_conexion()
    try:
        with conn.cursor() as cursor:
            cursor.execute("DELETE FROM lotes_semillas WHERE id = %s", (lote_id,))
            conn.commit()
            if cursor.rowcount == 0:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="El lote indicado no existe.",
                )
            return {"eliminado": True, "id": lote_id}
    finally:
        conn.close()

