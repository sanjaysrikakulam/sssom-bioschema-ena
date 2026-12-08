"""Dump non-empty cells of an xlsx (stdlib only). Usage: dump_xlsx.py FILE.xlsx"""
import sys, zipfile, re
import xml.etree.ElementTree as ET
NS = {'m': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
RNS = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id'
z = zipfile.ZipFile(sys.argv[1])
ss = []
if 'xl/sharedStrings.xml' in z.namelist():
    for si in ET.fromstring(z.read('xl/sharedStrings.xml')).findall('m:si', NS):
        ss.append(''.join(t.text or '' for t in si.iter('{%s}t' % NS['m'])))
rels = {r.get('Id'): r.get('Target') for r in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
wb = ET.fromstring(z.read('xl/workbook.xml'))
for sh in wb.find('m:sheets', NS):
    target = rels[sh.get(RNS)]
    path = 'xl/' + target.lstrip('/').replace('xl/', '')
    root = ET.fromstring(z.read(path))
    print('=== SHEET:', sh.get('name'))
    for mc in root.iter('{%s}mergeCell' % NS['m']):
        pass
    for c in root.iter('{%s}c' % NS['m']):
        v = c.find('m:v', NS); t = c.get('t'); val = None
        if t == 's' and v is not None: val = ss[int(v.text)]
        elif t == 'inlineStr':
            val = ''.join(x.text or '' for x in c.iter('{%s}t' % NS['m']))
        elif v is not None: val = v.text
        if val not in (None, ''):
            print(c.get('r'), '|', val.replace('\n', ' / '))
