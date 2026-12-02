"""Refresh GitHub metadata, validate records, and render deterministic indexes."""
import argparse
import json
import os
from datetime import datetime
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
def read(name):
    return json.loads((ROOT / name).read_text(encoding='utf-8'))
def write(name, text):
    path = ROOT / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding='utf-8')
def clean_url(url):
    u = urlsplit(url)
    if u.scheme != 'https' or not u.netloc:
        raise ValueError('Expected HTTPS source URL')
    return urlunsplit((u.scheme, u.netloc.lower(), u.path.rstrip('/'), '', ''))
def cell(value):
    return str(value or '未确认').replace('|', '\\|').replace('\n', ' ')
def role_group(item):
    return 'development' if item['role'] == 'development' else ('quality' if item['role'] in ('sdet', 'evaluation') else 'unknown')

def group_title(track, role):
    return ('AI Infra' if track == 'infra' else 'Agent') + {'development': ' 开发', 'quality': ' 测开 / 测试 / 测评', 'unknown': ' 岗位未确认'}[role]

def validate(resources, interviews):
    seen = set()
    for item in interviews:
        for field in ('id','track','company','title','url','discovered_at','source_type','verification','summary','tags','role','role_title','role_evidence','platform','relevance'):
            if not item.get(field):
                raise ValueError(f'Missing {field}: {item}')
        if item['track'] not in ('infra','agent'):
            raise ValueError('Unknown interview track')
        if item['role'] not in ('development', 'sdet', 'evaluation', 'unknown'):
            raise ValueError('Unknown interview role')
        if item['relevance'] not in ('direct', 'related'):
            raise ValueError('Unknown interview relevance')
        url = clean_url(item['url']).replace('https://api-cdn.nowcoder.com/', 'https://www.nowcoder.com/')
        if url in seen:
            raise ValueError(f'Duplicate source URL: {url}')
        seen.add(url)
        for key in ('discovered_at','published_at','interview_date','checked_at'):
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

LLM 推理框架学习资料与大厂 AI Infra / Agent 面经索引。覆盖开发、测试开发及测评岗位，保留原帖岗位、平台与核验状态。

[学习路线](docs/learning-path.md) · [收录规则](docs/update-policy.md) · [面经月报](interviews/README.md) · [来源与检索](docs/search-sources.md) · [原始数据](data/)

## 推理框架学习资料

star 为最近核验快照；组内按 star 降序。生产框架适合源码对照，教学实现适合起步。

'''
    for category in dict.fromkeys(x['category'] for x in resources):
        header += f'### {category}\n\n| 项目 | Star | 核验日期 | 学什么 |\n| --- | ---: | --- | --- |\n'
        for x in sorted((x for x in resources if x['category']==category), key=lambda x:-x['stars']):
            header += f"| [{x['repo']}]({x['url']}) | {x['stars']:,} | {x['checked_at']} | {cell(x['learn'])} |\n"
        header += '\n'
    header += '## 最近发现的面经\n\n按收录发现时间排序；旧文章新收录不代表近期面试。日期未知明确留空。\n\n'
    for track in ('infra', 'agent'):
        for role in ('development', 'quality', 'unknown'):
            items = [x for x in interviews if x['track'] == track and role_group(x) == role]
            if role == 'unknown' and not items:
                continue
            header += '### ' + group_title(track, role) + '\n\n'
            header += table(sorted(items, key=lambda x:(x['discovered_at'],x['id']), reverse=True)[:6])
    header += '\n## 更新方式\n\nGitHub Actions 刷新项目热度；联网搜索任务收集面经并回查来源。按月归档，同月持续更新。详见[更新规则](docs/update-policy.md)。\n'
    write('README.md', header)
    months = sorted({x['discovered_at'][:7] for x in interviews}, reverse=True)
    write('interviews/README.md', '# 面经月报索引\n\n按发现月份归档，非面试发生月份。\n\n' + ''.join(f'- [{m}]({m}.md)\n' for m in months))
    for month in months:
        text = f'# {month} AI Infra / Agent 面经\n\n历史补录以实际面试日期为准；真实性为作者自述，核验只确认页面内容。\n\n'
        for track in ('infra', 'agent'):
            for role in ('development', 'quality', 'unknown'):
                items = [x for x in interviews if x['track'] == track and role_group(x) == role and x['discovered_at'].startswith(month)]
                if role == 'unknown' and not items:
                    continue
                text += '## ' + group_title(track, role) + '\n\n'
                text += table(items)
        write(f'interviews/{month}.md',text)

def table(items):
    if not items:
        return '本分类尚无已收录来源。\n\n'
    text='| 公司 | 岗位 / 平台 | 来源 | 面试日期 | 发现日期 | 核验与类型 | 主题摘要 |\n| --- | --- | --- | --- | --- | --- | --- |\n'
    for x in items:
        text+=f"| {cell(x['company'])} | {cell(x['role_title'])} / {cell(x['platform'])}（{'相关参考' if x['relevance'] == 'related' else '直接相关'}） | [{cell(x['title'])}]({x['url']}) | {cell(x.get('interview_date'))} | {x['discovered_at']} | {cell(x['source_type'])}；{cell(x['verification'])} | {cell(x['summary'])} 标签：{cell('、'.join(x['tags']))} |\n"
    return text+'\n'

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
