"""Build the self-contained offline viewer from the eight clips and their posters."""
import base64,json
from pathlib import Path
root=Path(__file__).resolve().parent
def as_uri(p,mime):
    return 'data:'+mime+';base64,'+base64.b64encode(p.read_bytes()).decode()
rows=[[as_uri(p,'video/mp4'),as_uri(root/'posters'/(p.stem+'.webp'),'image/webp')] for p in sorted((root/'clips').glob('*.mp4'))]
assert len(rows)==8
html=(root/'index.html').read_text('utf-8')
(root/'town-eyecatch.html').write_text(html.replace('const bundle=null;', 'const bundle='+json.dumps(rows)+';'),encoding='utf-8')
