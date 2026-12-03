from pathlib import Path
import csv
import sqlite3

BASE = Path(__file__).resolve().parent
with sqlite3.connect(":memory:") as db:
    db.executescript((BASE / "esquema.sql").read_text(encoding="utf-8"))
    with (BASE / "envios_simulados.csv").open(encoding="utf-8", newline="") as f:
        db.executemany("INSERT INTO envios VALUES (?,?,?,?,?,?,?)", list(csv.reader(f))[1:])
    assert db.execute("SELECT COUNT(*) FROM envios").fetchone()[0] == 528
    assert db.execute("SELECT COUNT(*) FROM envios WHERE estado='Cancelado' AND (ingreso_centavos<>0 OR costo_centavos<>0)").fetchone()[0] == 0
    assert db.execute("SELECT COUNT(DISTINCT substr(fecha,1,7)) FROM envios").fetchone()[0] == 6
    out = BASE / "resultados"
    out.mkdir(exist_ok=True)
    for bloque in (BASE / "consultas.sql").read_text(encoding="utf-8").strip().split("\n\n"):
        encabezado, consulta = bloque.split("\n", 1)
        nombre = encabezado.removeprefix("-- ")
        cursor = db.execute(consulta)
        filas = cursor.fetchall()
        with (out / (nombre + ".csv")).open("w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow([col[0] for col in cursor.description])
            w.writerows(filas)
        print(nombre, len(filas), "filas")
    with (out / "validacion_pronostico.csv").open(encoding="utf-8") as f:
        filas = list(csv.DictReader(f))
        assert len(filas) == 3
        wape = 100*sum(float(x["error_absoluto"]) for x in filas)/sum(float(x["real"]) for x in filas)
        print(f"WAPE: {wape:.2f}%")
