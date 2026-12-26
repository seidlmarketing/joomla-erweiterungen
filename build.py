#!/usr/bin/env python3
"""Build installable ZIPs and Joomla update feeds from the source directories."""
from pathlib import Path
import hashlib,zipfile,xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent
BASE='https://raw.githubusercontent.com/seidlmarketing/joomla-erweiterungen/main'
(ROOT/'Updates').mkdir(exist_ok=True)
checks=[]
for category in ('Komponenten','Module'):
 for source in sorted((ROOT/category).iterdir()):
  if not source.is_dir(): continue
  manifest=next(source.glob('*.xml')); m=ET.parse(manifest).getroot()
  version=m.findtext('version'); name=source.name
  archive=ROOT/category/f'{name}-{version}.zip'
  with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
   for f in sorted(source.rglob('*')):
    if f.is_file() and not f.name.startswith('.'): z.write(f,f.relative_to(source))
  digest=hashlib.sha256(archive.read_bytes()).hexdigest()
  checks.append(f'{digest}  {archive.relative_to(ROOT)}')
  tree=ET.Element('updates'); u=ET.SubElement(tree,'update')
  for key,val in {'name':m.findtext('name'),'description':'SEIDL Joomla 6 Update','element':name,'type':m.get('type'),'version':version,'client':'site' if category=='Module' else 'administrator'}.items(): ET.SubElement(u,key).text=val
  downloads=ET.SubElement(u,'downloads')
  ET.SubElement(downloads,'downloadurl',{'type':'full','format':'zip'}).text=f'{BASE}/{category}/{archive.name}'
  ET.SubElement(ET.SubElement(u,'tags'),'tag').text='stable'
  ET.SubElement(u,'targetplatform',{'name':'joomla','version':r'6\.[0-9]+'})
  ET.SubElement(u,'php_minimum').text='8.3'
  ET.SubElement(u,'sha256').text=digest
  ET.indent(tree)
  ET.ElementTree(tree).write(ROOT/'Updates'/f'{name}.xml',encoding='utf-8',xml_declaration=True)
(ROOT/'SHA256SUMS.txt').write_text('\n'.join(checks)+'\n')
print(f'Built {len(checks)} packages and update feeds')
