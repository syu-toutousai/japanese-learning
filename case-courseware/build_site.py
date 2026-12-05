# -*- coding: utf-8 -*-
import json, sys, datetime
sys.path.insert(0, '.')
from data import C_POINTS, P_CASES, M_CASES, POLY, C_NAMES, C_META, all_points
from matrix_data import MATRIX, MATRIX_HEADERS

TPLT = 'template.html'
OUT = 'index.html'

P_CN = {
    'P01': '原因·理由', 'P02': '目的·意图', 'P03': '条件·前提', 'P04': '让步', 'P05': '对比·逆接',
    'P06': '根据·证据', 'P07': '同时·伴随', 'P08': '先行·起点', 'P09': '后续·期限', 'P10': '期间·范围',
    'P11': '即时·直后', 'P12': '频率·反复', 'P13': '话题·领域', 'P14': '对象·对向', 'P15': '角色·资格',
    'P16': '基准·评价', 'P17': '手段·媒介', 'P18': '范围·界限·例外', 'P19': '代替·交换', 'P20': '附加·列举·代表',
    'P21': '程度·比例', 'P22': '比况·样态', 'P23': '受益·受害', 'P24': '契机·动机',
}
M_CN = {
    'M01': '确信', 'M02': '推量', 'M03': '说明·纳得', 'M04': '义务·当为', 'M05': '禁止·不必要', 'M06': '可能·困难',
    'M07': '愿望·期待', 'M08': '后悔·遗憾', 'M09': '评价·感叹', 'M10': '证据性', 'M11': '意志·决心', 'M12': '必然·不可避',
}

headers = MATRIX_HEADERS
matrix = MATRIX

cmeta = {
    cid: {'layer': layer, 'oblique': oblique, 'pMap': pmap, 'note': note}
    for cid, (layer, oblique, pmap, note) in C_META.items()
}

c_cases = []
for cid in range(34):
    meta = cmeta.get(cid, {})
    points = [{'form': f, 'example': e} for f, e in C_POINTS.get(cid, [])]
    c_cases.append({
        'id': f'C{cid:02d}',
        'num': cid,
        'name': C_NAMES[cid],
        'layer': meta.get('layer') or ('S0 実体格' if cid < 20 else 'S1 関係名詞格'),
        'oblique': meta.get('oblique', 0),
        'pMap': meta.get('pMap') or '—',
        'note': meta.get('note') or '',
        'points': points,
    })

p_cases = []
for p in P_CASES:
    p_cases.append({
        'id': p['id'], 'name': p['name'], 'cn': P_CN.get(p['id'], ''),
        'definition': p['definition'], 'connection': p['connection'],
        'c': p['c'], 'classical': p['classical'], 'n1': p['n1'],
        'oblique': p['oblique'], 'subjectivity': p['subjectivity'],
        'note': p['note'],
        'points': [{'form': f, 'example': e} for f, e in p['points']],
    })

m_cases = []
for m in M_CASES:
    m_cases.append({
        'id': m['id'], 'name': m['name'], 'cn': M_CN.get(m['id'], ''),
        'note': m['note'],
        'oblique': '—（非格）',
        'points': [{'form': f, 'example': e} for f, e in m['points']],
    })

poly = [{'form': a, 'layers': b, 'labels': c, 'test': d, 'examples': e} for a, b, c, d, e in POLY]
points = all_points()

DATA = {
    'cCases': c_cases,
    'pCases': p_cases,
    'mCases': m_cases,
    'poly': poly,
    'points': points,
    'matrix': matrix,
    'matrixHeaders': headers,
}

json_data = json.dumps(DATA, ensure_ascii=False, indent=1)
json_data = json_data.replace('</', '<\\/')

with open(TPLT, encoding='utf-8') as f:
    html = f.read()
html = html.replace('__DATA__', json_data)
html = html.replace('__BUILD__', datetime.date.today().isoformat())
with open(OUT, 'w', encoding='utf-8') as f:
    f.write(html)

print('wrote', OUT, len(html), 'chars')
print('C', len(c_cases), 'P', len(p_cases), 'M', len(m_cases), 'points', len(points))
print('matrix', len(matrix), 'x', len(matrix[0]))
