"""Ejemplo reproducible con datos simulados. Ejecutar: python analisis.py."""
from pathlib import Path
import csv
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

ROOT = Path(__file__).resolve().parent
# Importes ficticios en ARS constantes. No son cotizaciones del caso original.
PROVEEDORES = {
    'A': {'implementacion': 2_800_000, 'equipo': 1_400_000, 'abono': 240_000, 'inicio': 3},
    'B': {'implementacion': 950_000, 'equipo': 1_400_000, 'abono': 95_000, 'inicio': 1},
}
rows = []
for nombre, p in PROVEEDORES.items():
    acumulado = p['implementacion'] + p['equipo']
    rows.append([nombre, 0, acumulado, acumulado])
    for mes in range(1, 37):
        gasto = p['abono'] if mes >= p['inicio'] else 0
        acumulado += gasto
        rows.append([nombre, mes, gasto, acumulado])
with (ROOT / 'costos_simulados.csv').open('w', encoding='utf-8', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['proveedor', 'mes', 'desembolso_ars', 'acumulado_ars'])
    writer.writerows(rows)

fig, ax = plt.subplots(figsize=(9, 4.7))
for nombre in PROVEEDORES:
    serie = [r for r in rows if r[0] == nombre]
    ax.plot([r[1] for r in serie], [r[3] / 1e6 for r in serie], label=f'Proveedor {nombre}', linewidth=2.6)
ax.set_title('Evolución del costo acumulado a 36 meses', loc='left', fontweight='bold', pad=15)
ax.set_xlabel('Mes'); ax.set_ylabel('Millones de ARS constantes')
ax.set_xticks([0, 6, 12, 18, 24, 30, 36]); ax.grid(axis='y', alpha=.22)
ax.spines[['top','right']].set_visible(False); ax.legend(frameon=False)
fig.text(.1,.015,'Datos simulados para portfolio; no constituyen cotizaciones reales.',fontsize=9)
fig.tight_layout(rect=(0,.045,1,1)); fig.savefig(ROOT / 'evolucion-costos.png', dpi=160); plt.close(fig)

criterios = [('Funcional',.35,90,58),('Proveedor',.30,82,28),('Económico',.20,40,78),('Técnico',.15,84,62)]
with (ROOT / 'evaluacion_simulada.csv').open('w', encoding='utf-8', newline='') as f:
    writer=csv.writer(f);writer.writerow(['criterio','peso','puntaje_A','puntaje_B']);writer.writerows(criterios)
assert abs(sum(r[1] for r in criterios)-1)<1e-9
for i, nombre in enumerate(PROVEEDORES):
    total = sum(r[1]*r[2+i] for r in criterios)
    costo = next(r[3] for r in rows if r[0]==nombre and r[1]==36)
    print(f'{nombre}: puntaje {total:.2f}/100, costo acumulado ARS {costo:,}')
