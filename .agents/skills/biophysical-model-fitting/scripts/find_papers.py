"""按拟合算法、实验记录或 R 编号检索本技能的文献卡。"""
from pathlib import Path
import argparse
import re
import sys
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
ALIASES = (
    ('电流钳', 'current clamp', 'current-clamp', '注入电流', '电流注入', '噪声电流'),
    ('电压钳', 'voltage clamp', 'voltage-clamp', '钳制电压'),
    ('粒子群', 'pso', 'particle swarm'),
    ('差分进化', 'differential evolution'),
    ('贝叶斯优化', 'bayesian optimization', 'bayesian optimisation', '高斯过程代理'),
    ('帕累托', 'pareto'),
    ('海马', 'hippocamp', 'ca1', 'ca3'),
    ('突触', 'synap', 'epsc', 'epsp'),
    ('电导', 'conductance'),
    ('放电', 'spike', 'spiking', '发放'),
    ('钙成像', 'calcium imaging', '荧光'),
    ('留出刺激', '留出整种刺激', '留出协议', '留出新刺激', '留一协议', '跨刺激', '留出整种协议'),
    ('留出试次', '逐试次留出', '留出重复'),
    ('独立细胞', '新细胞', '独立制备'),
    ('可辨识性', '可识别性', 'identifiability'),
)
def normalized(value):
    return unicodedata.normalize('NFKC', value).lower().replace('–','-').replace('−','-').replace('‑','-')

def options(term):
    term = normalized(term)
    return next(([normalized(x) for x in group] for group in ALIASES if term in [normalized(x) for x in group]), [term])

def number(p):
    return int(p.stem[1:])

def line_field(text, name):
    prefix = '- **' + name + '**　'
    return next((row[len(prefix):] for row in text.splitlines() if row.startswith(prefix)), '')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('query', nargs='+', help='R 编号或检索词。多个词均需匹配，可用引号保留英文短语。')
    parser.add_argument('--limit', type=int, default=8, help='最多显示几篇，默认 8')
    parser.add_argument('--empirical', action='store_true', help='限定到拥有实测拟合专页记录的 112 篇')
    args = parser.parse_args()
    if args.limit < 1:
        parser.error('--limit 须为正整数')
    keywords = []
    ids = set()
    for q in args.query:
        match = re.fullmatch(r'r0*([1-9]\d*)', q, re.I)
        if match:
            ids.add(int(match[1]))
        else:
            keywords.append(options(q))
    matches = []
    papers = ROOT / 'references' / 'papers'
    for path in papers.glob('R*.md'):
        if ids and number(path) not in ids:
            continue
        body = path.read_text(encoding='utf8')
        if args.empirical and '## 实测数据与参数' not in body:
            continue
        heading = body.splitlines()[0][2:]
        method = line_field(body, '算法')
        design = line_field(body, '检验设计')
        heading_fields = normalized(' '.join([heading, method, design, line_field(body,'研究方向')]))
        evidence = normalized(body.split('## 原文与材料')[0].split('## 应用于自己的模型')[0])
        design_evidence = normalized(design + ' ' + line_field(body,'原著实际检验'))
        def field_for(group):
            if design_evidence.strip() and group[0] in ('留出刺激','留出试次','独立细胞'):
                return design_evidence
            return evidence
        if any(not any(term in field_for(group) for term in group) for group in keywords):
            continue
        score = sum(max(5 * int(t in heading_fields) + min(3,evidence.count(t)) for t in group) for group in keywords)
        score += sum(3 for group in keywords if group[0] in normalized(design))
        matches.append((-score, number(path), heading, method, design, path))
    matches.sort()
    if not matches:
        print('未找到匹配文献。可改用单个术语、近义词或文献编号。')
        return
    print('匹配 %d 篇，显示 %d 篇。' % (len(matches), min(len(matches),args.limit)))
    for _,_,heading,method,design,path in matches[:args.limit]:
        print(heading)
        print('  ' + method + ('　｜　' + design if design else ''))
        print('  ' + path.relative_to(ROOT).as_posix())

if __name__ == '__main__':
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    main()

