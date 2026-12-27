"""20261226 (Edgar: el desgaste inicial de los fundadores debe ir en el piloto). Arma la tabla del cambio anual de desgaste por
año de edad, a partir de las fotos anuales de terminos_vivos de un piloto SIN desgaste, y la resume para fundadores de cada edad.
Uso (desde la raíz del repositorio): python programas/utilidades_ofat/tabla_desgaste_inicial.py CARPETA_PILOTO SALIDA.json
Cambio de una foto, en años por año: bajo tolerancia × umbral, (umbral − tiene)/umbral; sobre (2 − tolerancia) × umbral,
−min(1, (tiene − umbral)/umbral); en medio o con umbral 0, 0. Es la regla diaria de DESGASTE_ACUMULADO aplicada a un día por año,
sin la condición de dos días seguidos, que una foto anual no puede comprobar."""
import collections, csv, glob, json, os, random, statistics as S, sys
TOL = (0.85, 0.70, 0.50, 0.40)
CAMPOS = (('Energy', 'Umbral_E'), ('Security', 'Umbral_S'), ('Social', 'Umbral_Soc'), ('Esteem', 'Umbral_Est'))
def cambio(x, u, tol):
    return 0.0 if u <= 0 else (u - x) / u if x < tol * u else -min(1.0, (x - u) / u) if x > (2 - tol) * u else 0.0
tabla, personas = collections.defaultdict(list), collections.defaultdict(list)
for k, f in enumerate(sorted(glob.glob(os.path.join(sys.argv[1], '*', 'terminos_vivos_S*.csv')))):
    for r in csv.DictReader(open(f, encoding='utf-8-sig')):
        d = [round(cambio(float(r[v]), float(r[u]), t), 4) for (v, u), t in zip(CAMPOS, TOL)]
        tabla[int(float(r['Edad_Anos']))].append(d)
        personas[k, r['Agente_ID']].append((int(r['Tick']), d))
maxima = max(tabla)
assert all(tabla.get(e) for e in range(maxima + 1)), 'hay edades sin datos'
with open(sys.argv[2], 'w', encoding='utf-8', newline='\n') as f:
    json.dump({'origen': os.path.basename(os.path.normpath(sys.argv[1])), 'orden': ['Energia', 'Seguridad', 'Social', 'Estima'],
               'por_edad': [tabla[e] for e in range(maxima + 1)]}, f, separators=(',', ':'))
print('fotos', sum(map(len, tabla.values())), 'edad máxima', maxima, 'menos fotos en una edad', min(map(len, tabla.values())))
R = random.Random(1)
for ed in (5, 10, 20, 30, 40, 50, 60, 70, 80):
    s = [[sum(z) for z in zip(*(R.choice(tabla[e]) for e in range(ed)))] for _ in range(1000)]
    print('edad', ed, 'media', [round(S.mean(z[i] for z in s), 1) for i in range(4)], 'desviación', [round(S.stdev(z[i] for z in s), 1) for i in range(4)])
for i, n in enumerate(('Energia', 'Seguridad', 'Social', 'Estima')):  # ¿quien carece un año carece el siguiente?
    p = [(a[1][i], b[1][i]) for q in personas.values() for a, b in zip(q, q[1:]) if b[0] - a[0] == 365]
    if S.pstdev(x for x, _ in p) > 0: print('correlación de un año al siguiente,', n, round(S.correlation(*zip(*p)), 2))
