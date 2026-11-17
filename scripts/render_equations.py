#!/usr/bin/env python3
"""Render the report's actual LaTeX equations with Matplotlib mathtext."""
import hashlib
import json
from pathlib import Path
import re
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.mathtext import MathTextParser
from matplotlib.font_manager import FontProperties

source=Path('reports/research_report.md').read_text()
out=Path('artifacts/report_math');out.mkdir(parents=True,exist_ok=True)
expressions=re.findall(r'\$\$(.*?)\$\$',source,re.S)
without_blocks=re.sub(r'\$\$.*?\$\$','',source,flags=re.S)
expressions+=re.findall(r'(?<!\$)\$([^$\n]+)\$(?!\$)',without_blocks)
manifest={}
parser=MathTextParser('agg')
for expression in dict.fromkeys(expressions):
    clean=' '.join(expression.strip().split())
    renderable=re.sub(r'\\(mathbf|mathrm|mathbb)([A-Za-z0-9])',r'\\\1{\2}',clean)
    digest=hashlib.sha256(expression.encode()).hexdigest()[:16]
    target=out/(digest+'.png')
    fig=plt.figure(figsize=(12,.6));fig.text(.02,.5,'$'+renderable+'$',fontsize=16,va='center')
    try:
        fig.savefig(target,dpi=200,bbox_inches='tight',pad_inches=.04,transparent=True)
    except Exception as error:
        raise RuntimeError('Unrendered mathematical expression: '+expression) from error
    finally:plt.close(fig)
    # Crop whitespace from the fixed-width canvas for inline use.
    from PIL import Image
    im=Image.open(target);box=im.getbbox()
    if box:im.crop(box).save(target)
    depth=float(parser.parse('$'+renderable+'$',dpi=200,prop=FontProperties(size=16)).depth)
    manifest[clean]={'path':str(target.resolve()),'depth_pixels':depth}
(out/'manifest.json').write_text(json.dumps(manifest,indent=2))
print('Rendered',len(manifest),'unique equations')
