"""Ejecuta notebooks de Python puro en procesos independientes y guarda sus salidas."""
import base64
import contextlib
import io
import json
from pathlib import Path
import subprocess
import sys

def ejecutar(ruta):
    libro = json.loads(ruta.read_text(encoding='utf8'))
    entorno = {'__name__': '__main__'}
    numero = 0
    for celda in libro['cells']:
        if celda['cell_type'] != 'code':
            continue
        numero += 1
        celda['execution_count'] = numero
        salida = io.StringIO()
        with contextlib.redirect_stdout(salida):
            exec(compile(''.join(celda['source']), str(ruta), 'exec'), entorno)
        celda['outputs'] = []
        if salida.getvalue():
            celda['outputs'].append(dict(output_type='stream', name='stdout', text=salida.getvalue()))
        graficos = celda.get('metadata', {}).get('graficos', [])
        if 'guardar' in entorno:
            graficos = ['P21','horas','brecha']
        for nombre in graficos:
            png = Path('results', nombre+'.png').read_bytes()
            datos = {'image/png':base64.b64encode(png).decode('ascii')}
            celda['outputs'].append(dict(output_type='display_data',data=datos,metadata={}))
    ruta.write_text(json.dumps(libro,ensure_ascii=False,indent=1),encoding='utf8')
    print(ruta, numero, 'celdas ejecutadas')

if __name__ == '__main__':
    if len(sys.argv)>1:
        ejecutar(Path(sys.argv[1]))
    else:
        for archivo in sorted(Path('.').glob('0[1-4]_*.ipynb')):
            subprocess.run([sys.executable, __file__, str(archivo)], check=True)
