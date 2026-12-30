"""Refresh GitHub metadata, validate records, and render deterministic indexes."""
import argparse
import json
import os
from datetime import datetime
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
def read(name):
    return json.loads((ROOT / name).read_text(encoding='utf-8'))
def write(name, text):
    path = ROOT / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + '\n', encoding='utf-8')
def clean_url(url):
    u = urlsplit(url)
    if u.scheme != 'https' or not u.netloc:
        raise ValueError('Expected HTTPS source URL')
    # Preserve article identity parameters; only remove known tracking fields.
    params = parse_qsl(u.query, keep_blank_values=True)
    if u.netloc.lower() == 'maimai.cn' and u.path == '/article/detail':
        params = [(k, v) for k, v in params if k == 'fid']
    else:
        tracking = {'sourcessr', 'entrancetype_var', 'spm', 'from', 'source'}
        params = [(k, v) for k, v in params
                  if k.lower() not in tracking and not k.lower().startswith('utm_')]
    return urlunsplit((u.scheme, u.netloc.lower(), u.path.rstrip('/'), urlencode(sorted(params)), ''))
def cell(value):
    return str(value or '未确认').replace('|', '\\|').replace('\n', ' ')
def role_group(item):
    return 'development' if item['role'] == 'development' else ('quality' if item['role'] in ('sdet', 'evaluation') else 'unknown')

def direction_defs():
    return {d['id']: d for d in read('data/directions.json')}

def tracks():
    return tuple(direction_defs())

def has_direction(item, direction):
    return direction in item['directions']

def direction_label(item):
    defs=direction_defs()
    return '、'.join(defs[d]['title'] for d in item['directions'])

def group_title(track, role):
    return direction_defs()[track]['title'] + {'development': ' 开发', 'quality': ' 测开 / 测试 / 测评', 'unknown': ' 岗位未确认'}[role]

def validate(resources, interviews):
    seen = set()
    for item in interviews:
        for field in ('id','track','company','title','url','discovered_at','source_type','verification','summary','tags','role','role_title','role_evidence','platform','relevance','original_website'):
            if not item.get(field):
                raise ValueError(f'Missing {field}: {item}')
        if item['track'] not in tracks():
            raise ValueError('Unknown interview track')
        dirs = item.get('directions')
        if not isinstance(dirs, list) or not dirs or len(dirs) != len(set(dirs)) or set(dirs) - set(tracks()):
            raise ValueError('Invalid content directions')
        if item['track'] not in dirs or ('unknown' in dirs and len(dirs) != 1):
            raise ValueError('Invalid primary or unknown direction')
        if any(not item.get('direction_evidence', {}).get(d) for d in dirs):
            raise ValueError('Missing direction evidence')
        if item['role'] not in ('development', 'sdet', 'evaluation', 'unknown'):
            raise ValueError('Unknown interview role')
        if item['relevance'] not in ('direct', 'related'):
            raise ValueError('Unknown interview relevance')
        if item.get('original_url'):
            clean_url(item['original_url'])
        if len(item.get('topic_ids', [])) != len(set(item.get('topic_ids', []))):
            raise ValueError('Duplicate topic annotation')
        known_topics = {t['id'] for t in read('data/topics.json')}
        if set(item.get('topic_ids', [])) - known_topics:
            raise ValueError('Unknown topic annotation')
        url = clean_url(item['url']).replace('https://api-cdn.nowcoder.com/', 'https://www.nowcoder.com/')
        if url in seen:
            raise ValueError(f'Duplicate source URL: {url}')
        seen.add(url)
        for key in ('discovered_at','published_at','interview_date','checked_at','coverage_date'):
            if item.get(key):
                datetime.strptime(item[key], '%Y-%m-%d')
    for item in resources:
        clean_url(item['url'])
        if not isinstance(item.get('stars'), int) or item['stars'] < 0:
            raise ValueError('Invalid stars')
def refresh(resources):
    errors = []
    for item in resources:
        headers = {'Accept': 'application/vnd.github+json', 'User-Agent': 'ai-infra-agent-hub'}
        if os.environ.get('GH_TOKEN'):
            headers['Authorization'] = 'Bearer ' + os.environ['GH_TOKEN']
        try:
            with urlopen(Request('https://api.github.com/repos/' + item['repo'], headers=headers), timeout=25) as response:
                meta = json.load(response)
            item.update(stars=meta['stargazers_count'], pushed_at=meta['pushed_at'], checked_at=datetime.now().date().isoformat())
        except Exception as exc:
            errors.append({'repo': item['repo'], 'error': str(exc)})
    write('data/metadata-status.json', json.dumps({'failed_sources': errors}, ensure_ascii=False, indent=2)+'\n')
    return errors

def render(resources, interviews):
    header = '''# AI Infra & Agent Learning Hub

AI相关开发、测试、测开与评测面经，先宽搜，再依正文归类：Infra、Agent、AI平台、应用/RAG、模型训练及评测。原岗位名称与内容方向独立，多方向可交叉；来源总数去重。

[方向分类](docs/direction-index.md) · [学习路线](docs/learning-path.md) · [收录规则](docs/update-policy.md) · [面经月报](interviews/README.md) · [公司分类](companies/README.md) · [总热门问题](docs/hot-questions.md) · [年初至今索引](docs/history-index.md) · [来源与检索](docs/search-sources.md) · [原始数据](data/)

## 推理框架学习资料

star 为最近核验快照；组内按 star 降序。生产框架适合源码对照，教学实现适合起步。

'''
    for category in dict.fromkeys(x['category'] for x in resources):
        header += f'### {category}\n\n| 项目 | Star | 核验日期 | 学什么 |\n| --- | ---: | --- | --- |\n'
        for x in sorted((x for x in resources if x['category']==category), key=lambda x:-x['stars']):
            header += f"| [{x['repo']}]({x['url']}) | {x['stars']:,} | {x['checked_at']} | {cell(x['learn'])} |\n"
        header += '\n'
    header += '## 最近发现的面经\n\n按整篇面经收录，保留算法、编程和通用开发题。按收录发现时间排序；旧文章新收录不代表近期面试。日期未知明确留空。\n\n'
    for track in tracks():
        for role in ('development', 'quality', 'unknown'):
            items = [x for x in interviews if has_direction(x, track) and role_group(x) == role]
            if not items:
                continue
            header += '### ' + group_title(track, role) + '\n\n'
            header += table(sorted(items, key=lambda x:(x['discovered_at'],x['id']), reverse=True)[:6])
    header += '\n## 热门主题摘要\n\n' + hot_table(eligible(interviews), read('data/topics.json'), limit=6)
    header += '\n## 更新方式\n\n每周三、周六更新。GitHub Actions 在北京时间08:00搜索面经候选，配置密钥后自动核验、分类并提交，09:17刷新项目热度。配置见[Actions说明](docs/github-actions.md)。按月归档，同月持续更新。详见[更新规则](docs/update-policy.md)。\n'
    write('README.md', header)
    render_reports(interviews)
    archive = lambda x: (x.get('coverage_date') or '日期未明')[:7]
    months = sorted({archive(x) for x in interviews}, key=lambda m: '' if m=='日期未明' else m, reverse=True)
    write('interviews/README.md', '# 面经月报索引\n\n按面试日、原帖日或注明的报道日归档。日期未明单列。\n\n' + ''.join(f'- [{m}]({m}.md)\n' for m in months))
    for month in months:
        text = f'# {month} AI 开发 / 测试面经\n\n优先按面试日归档，其次采用原帖日或注明的报道日。合集按代表小节计一次。日期证据见[历史索引](../docs/history-index.md)。\n\n'
        for track in tracks():
            for role in ('development', 'quality', 'unknown'):
                items = [x for x in interviews if has_direction(x, track) and role_group(x) == role and archive(x) == month]
                if not items:
                    continue
                text += '## ' + group_title(track, role) + '\n\n'
                text += table(items)
        write(f'interviews/{month}.md',text)

def original_link(x):
    return f"[原帖]({x['original_url']})" if x.get('original_url') else '未找到原帖'

def table(items):
    if not items:
        return '本分类尚无已收录来源。\n\n'
    text='| 公司 | 岗位 | 内容方向 / 依据 | 标题 | 原帖地址 | 来源网站 | 面试日期 | 发现日期 | 核验与类型 | 主题摘要 |\n| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |\n'
    for x in items:
        evidence = f"；[核验页]({x['evidence_url']})" if x.get('evidence_url') else ''
        text+=f"| {cell(x['company'])} | {cell(x['role_title'])}（{'相关参考' if x['relevance'] == 'related' else '直接相关'}） | {cell(direction_label(x))}；{cell('；'.join(dict.fromkeys(x['direction_evidence'].values())))} | {cell(x['title'])} | {original_link(x)} | {cell(x['original_website'])} | {cell(x.get('interview_date'))} | {x['discovered_at']} | {cell(x['source_type'])}；{cell(x['verification'])}{evidence} | {cell(x['summary'])} |\n"
    return text+'\n'

def eligible(items):
    start = read('data/backfill-status.json')['window_start']
    end = read('data/backfill-status.json')['window_end']
    out, seen = [], set()
    for x in items:
        d=x.get('coverage_date')
        key=clean_url(x.get('original_url') or x['url']).replace('https://api-cdn.nowcoder.com/', 'https://www.nowcoder.com/')
        if not d or not (start <= d <= end) or x.get('duplicate_of') or key in seen:
            continue
        if x.get('access_level') not in ('body_read','secondary_body','public_preview'):
            continue
        seen.add(key);out.append(x)
    return out

def topic_rows(items, topics):
    rows=[]
    for topic in topics:
        hits=[x for x in items if topic['id'] in x.get('topic_ids',[])]
        if hits: rows.append((topic,hits))
    return sorted(rows,key=lambda row:(-len(row[1]),row[0]['id']))

def hot_table(items, topics, limit=None):
    rows=[row for row in topic_rows(items,topics) if len(row[1])>=2]
    if limit:rows=rows[:limit]
    if not rows:return '样本不足，暂无达到2篇来源的重复主题。单篇主题仅作复习线索。\n\n'
    out='| 热门主题（编辑归纳） | 来源篇数 | 亲历自述篇数 | 其他/整理篇数 | 公开预览篇数 | 复习问题 |\n| --- | ---: | ---: | ---: | ---: | --- |\n'
    for t,hits in rows:
        first=sum(x['source_type'].startswith('亲历分享') for x in hits)
        previews=sum(x.get('access_level')=='public_preview' for x in hits)
        out+=f"| {t['title']} | {len(hits)} | {first} | {len(hits)-first} | {previews} | {t['question']} |\n"
    return out+'\n'

METHOD = """方向按正文可多选，单篇可出现在多个方向页，方向分组数量不能相加当总来源数。原岗位名称与内容方向独立，分类依据随来源展示。统计窗口：2026-01-01起，截至回补状态文件记载日期。按已读来源的人工主题标注计算，每来源每主题最多1次，显式转载剔除；仅摘要、日期不明、窗口外不进榜。二次报道日期入窗的来源单独标明，不能据此认定原帖年份。未证实的潜在转载仍可能重叠。榜单是本站样本的来源篇数，含亲历自述与其他/整理稿，不是独立面试场次或全网概率；公开预览列是前两类的子集，不能相加。只有至少2篇才称重复/热门主题。问题与复习建议为编辑归纳，不是逐字真题或公司标准答案。

"""

def render_reports(interviews):
    topics=read('data/topics.json');items=eligible(interviews)
    text='# 总热门问题\n\n'+METHOD+f'全库 {len(interviews)} 条，窗口内可用于主题统计 {len(items)} 条。\n\n'+hot_table(items,topics)
    for track in tracks():
        for role in ('development','quality','unknown'):
            group=[x for x in items if has_direction(x, track) and role_group(x)==role]
            if not group:continue
            text+='## '+group_title(track,role)+'\n\n'+hot_table(group,topics)
    stats=[]
    for t,hits in topic_rows(items,topics):
        text+='## '+t['title']+f'（{len(hits)}篇来源）\n\n'
        text+='编辑归纳问题：'+t['question']+'\n\n复习组织建议：'+t['study_notes']+'\n\n'
        text+='| 来源标题 | 原帖地址 | 来源网站 | 岗位 | 时间依据 | 核验页面 / 范围 |\n| --- | --- | --- | --- | --- | --- |\n'
        for x in hits:
            evidence=f"[核验页]({x.get('evidence_url') or x['url']})"
            text+=f"| {cell(x['title'])} | {original_link(x)} | {cell(x['original_website'])} | {cell(x['role_title'])} | {x['coverage_date']}；{cell(x['date_evidence'])} | {evidence}；{x['access_level']} |\n"
        text+='\n'
        stats.append({'topic_id':t['id'],'source_count':len(hits),'source_ids':[x['id'] for x in hits]})
    write('docs/hot-questions.md',text)
    write('data/topic-statistics.json',json.dumps(stats,ensure_ascii=False,indent=2)+'\n')
    companies=sorted({x.get('company_key',x['company']) for x in interviews})
    index='# 公司分类与各公司热门问题\n\n'+METHOD+'| 公司 | 全库来源 | 窗口内来源 |\n| --- | ---: | ---: |\n'
    for company in companies:
        all_company=[x for x in interviews if x.get('company_key',x['company'])==company]
        window=[x for x in items if x.get('company_key',x['company'])==company]
        filename=company.replace('/','-')+'.md'
        index+=f'| [{company}]({filename}) | {len(all_company)} | {len(window)} |\n'
        body='# '+company+'：面经与热门问题\n\n'+METHOD+'## 公司热门问题\n\n'+hot_table(window,topics)
        for track in tracks():
            for role in ('development','quality','unknown'):
                g=[x for x in all_company if has_direction(x, track) and role_group(x)==role]
                if g:body+='## '+group_title(track,role)+'\n\n'+table(g)
        body+='## 热门主题对应来源\n\n'
        for t,hits in topic_rows(window,topics):
            if len(hits)<2:continue
            body+='### '+t['title']+'\n\n'+t['question']+'\n\n'+t['study_notes']+'\n\n'+table(hits)
        write('companies/'+filename,body)
    write('companies/README.md',index)
    direction_index = '# 按内容方向分类\n\n按正文证据归类，允许多选；不根据岗位标题自动推定，待细分不是Agent兜底类。方向篇数可能交叉，总数仍按来源去重。\n\n'
    for d, definition in direction_defs().items():
        group = [x for x in interviews if has_direction(x, d)]
        direction_index += '## ' + definition['title'] + f'（{len(group)}篇）\n\n' + definition['scope'] + '\n\n' + table(group)
    write('docs/direction-index.md', direction_index)
    history='# 2026年初至今：历史月份索引\n\n'
    history+='这份索引按coverage_date归类，月报保留发现日期。面试日期优先，其次原帖日期，再次明确标注的二次报道日期；后者原帖年份可能未核验。原帖日期未知不伪造。\n\n'
    end=read('data/backfill-status.json')['window_end']
    month=read('data/backfill-status.json')['window_start'][:7]
    while month<=end[:7]:
        found=[x for x in items if x['coverage_date'].startswith(month)]
        history+=f'## {month}（{len(found)}条）\n\n'
        if found:
            history+='| 标题 | 原帖地址 | 来源网站 | 归档日期 | 日期证据 |\n| --- | --- | --- | --- | --- |\n'
            for x in found:history+=f"| {cell(x['title'])} | {original_link(x)} | {x['original_website']} | {x['coverage_date']} | {cell(x['date_evidence'])} |\n"
            history+='\n'
        else:history+='本轮未确认可归入本月的匹配来源，不表示该月没有面经。\n\n'
        year,m=map(int,month.split('-'));month=f'{year+(m==12):04d}-{m%12+1:02d}'
    excluded=[x for x in interviews if x['id'] not in {i['id'] for i in items}]
    history+='## 时间未确认或窗口外资料\n\n'+table(excluded)
    write('docs/history-index.md',history)

if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--refresh', action='store_true')
    args=parser.parse_args()
    resources,interviews=read('data/resources.json'),read('data/interviews.json')
    validate(resources,interviews)
    errors=refresh(resources) if args.refresh else []
    if args.refresh:
        write('data/resources.json',json.dumps(resources,ensure_ascii=False,indent=2)+'\n')
    render(resources,interviews)
    print(f'Validated {len(resources)} resources and {len(interviews)} interview sources; refresh failures: {len(errors)}')
    if errors:
        raise SystemExit(1)
