"""Comprime resultados_simulacion/<lote>/<bloque> en resultados_simulacion/_zip/<lote>/<bloque>.zip.
NO borra los originales. Cada zip se relee completo y se compara archivo por archivo (tamaño y CRC32)
contra el original; solo entonces se le quita el sufijo .parcial. Log: resultados_simulacion/_zip/zip_log.csv"""
import os, sys, time, zipfile, zlib
from concurrent.futures import ProcessPoolExecutor, as_completed
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'resultados_simulacion')
R = os.path.normpath(R)
Z = os.path.join(R, '_zip')


def crc(p):
    c = 0
    with open(p, 'rb') as f:
        while b := f.read(1 << 20):
            c = zlib.crc32(b, c)
    return c


def uno(origen, destino):
    t = time.time()
    if os.path.exists(destino):
        return destino, 'ya_existe', 0, 0, 0
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    parcial = destino + '.parcial'
    archivos = sorted(os.path.join(d, f) for d, _, fs in os.walk(origen) for f in fs)
    base = os.path.dirname(origen)
    with zipfile.ZipFile(parcial, 'w', zipfile.ZIP_DEFLATED, allowZip64=True, compresslevel=6) as z:
        for a in archivos:
            z.write(a, os.path.relpath(a, base))
    malos = 0
    with zipfile.ZipFile(parcial) as z:
        if z.testzip() is not None:
            malos += 1
        info = {i.filename: i for i in z.infolist()}
        if len(info) != len(archivos):
            malos += 1
        for a in archivos:
            i = info.get(os.path.relpath(a, base).replace(os.sep, '/'))
            if i is None or i.file_size != os.path.getsize(a) or i.CRC != crc(a):
                malos += 1
    if malos == 0:
        os.replace(parcial, destino)
    orig = sum(os.path.getsize(a) for a in archivos)
    return destino, 'ok' if malos == 0 else f'MAL({malos})', len(archivos), orig, time.time() - t


if __name__ == '__main__':
    tareas = []
    for lote in sorted(os.listdir(R)):
        L = os.path.join(R, lote)
        if lote.startswith('_') or not os.path.isdir(L):
            continue
        for b in sorted(os.listdir(L)):
            o = os.path.join(L, b)
            if os.path.isdir(o):
                tareas.append((o, os.path.join(Z, lote, b + '.zip')))
    os.makedirs(Z, exist_ok=True)
    with ProcessPoolExecutor(int(sys.argv[1]) if len(sys.argv) > 1 else 4) as ex:
        for f in as_completed([ex.submit(uno, *t) for t in tareas]):
            d, e, n, orig, s = f.result()
            fin = os.path.getsize(d) if os.path.exists(d) else 0
            linea = f'{time.strftime("%Y-%m-%d %H:%M:%S")},{os.path.relpath(d, Z)},{e},{n},{orig / 1e9:.2f} GB,{fin / 1e9:.2f} GB,{s:.0f} s'
            print(linea, flush=True)
            open(os.path.join(Z, 'zip_log.csv'), 'a', encoding='utf-8').write(linea + '\n')
