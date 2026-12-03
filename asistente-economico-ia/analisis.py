"""Motor determinista de demostración. No utiliza un modelo generativo."""
import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path


def numero(valor):
    try:
        n = Decimal(str(valor))
    except (InvalidOperation, ValueError):
        raise ValueError('Falta un dato numérico válido.')
    if not n.is_finite() or n < 0:
        raise ValueError('Los importes deben ser finitos y no negativos.')
    return n


def cargar():
    with Path(__file__).with_name('datos_simulados.csv').open(encoding='utf-8') as f:
        return {r['periodo']: r for r in csv.DictReader(f)}


def indicadores(r):
    v, c, g = (numero(r.get(k)) for k in ('ventas','costos_variables','gastos_fijos'))
    margen = v-c
    tasa = margen/v if v else None
    return {'ventas':v, 'costos_variables':c, 'gastos_fijos':g,
            'contribucion':margen, 'resultado_operativo':margen-g,
            'margen_pct':tasa*100 if tasa is not None else None,
            'punto_equilibrio':g/tasa if tasa is not None and tasa>0 else None}


def comparar(a,b):
    a,b=indicadores(a),indicadores(b)
    return {k:b[k]-a[k] for k in ('ventas','costos_variables','gastos_fijos','resultado_operativo')}


def escenario(r, cambio_ventas=0, cambio_costos=0, cambio_gastos=0):
    base=indicadores(r)
    cambios=[Decimal(str(x)) for x in (cambio_ventas,cambio_costos,cambio_gastos)]
    if any(not x.is_finite() or x < -100 for x in cambios):
        raise ValueError('Cada variación debe ser finita y mayor o igual a -100%.')
    return indicadores({k:base[k]*(1+p/100) for k,p in zip(('ventas','costos_variables','gastos_fijos'),cambios)})


def mostrar(d):
    for k,v in d.items():
        print(f'{k}: {v:,.2f}' if v is not None else f'{k}: no calculable con estos datos')


def main():
    datos=cargar()
    print('Datos ficticios | enero y febrero 2026 | importes en ARS')
    print('1: indicadores de febrero\n2: comparación febrero vs enero\n3: escenario +10% costos variables (otros importes constantes)')
    opcion=input('Elegí 1, 2 o 3: ').strip()
    if opcion=='1': mostrar(indicadores(datos['2026-02']))
    elif opcion=='2': mostrar(comparar(datos['2026-01'],datos['2026-02']))
    elif opcion=='3': mostrar(escenario(datos['2026-02'],cambio_costos=10))
    else: print('Consulta fuera del alcance. Elegí una opción disponible.')

if __name__=='__main__': main()
