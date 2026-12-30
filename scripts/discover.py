"""Best-effort public Bing RSS / DuckDuckGo discovery; never bypass a challenge."""
import concurrent.futures
from datetime import datetime, timedelta
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import urlencode, urlsplit, parse_qs, unquote
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
class Links(HTMLParser):
    def __init__(self):
        super().__init__(); self.results=[]; self.current=None
    def handle_starttag(self, tag, attrs):
        attrs=dict(attrs)
        if tag=='a' and 'result__a' in attrs.get('class','').split():
            url=attrs.get('href',''); url='https:'+url if url.startswith('//') else url
            url=parse_qs(urlsplit(url).query).get('uddg',[url])[0]
            self.current={'url':unquote(url),'title':''}
    def handle_data(self, data):
        if self.current: self.current['title']+=data
    def handle_endtag(self, tag):
        if tag=='a' and self.current:
            self.results.append(self.current);self.current=None

def search(task):
    engine,query=task
    url=('https://www.bing.com/search?'+urlencode({'q':query,'format':'rss'}) if engine=='bing' else 'https://html.duckduckgo.com/html/?'+urlencode({'q':query}))
    result={'engine':engine,'query':query,'search_url':url,'results':[]}
    try:
        req=Request(url,headers={'User-Agent':'AI-Interview-Hub/1.0 (public research)'})
        with urlopen(req,timeout=15) as response: body=response.read(2_000_000).decode('utf-8',errors='replace')
        if engine=='bing':
            for item in ET.fromstring(body).findall('./channel/item')[:8]:
                result['results'].append({'url':item.findtext('link'),'title':item.findtext('title'),'snippet':item.findtext('description')})
        else:
            if any(t in body.lower() for t in ['anomaly.js','challenge-form','unfortunately, bots']):
                raise ValueError('Public search challenge; stopped without bypass')
            parser=Links();parser.feed(body);result['results']=parser.results[:8]
        result['status']='results' if result['results'] else 'no_results'
    except Exception as exc:
        result.update(status='failed',error=str(exc)[:300])
    return result

def main():
    today=datetime.now(ZoneInfo('Asia/Shanghai')).date()
    state=json.loads((ROOT/'data/update-status.json').read_text())
    previous=state.get('last_successful_check_at') or state['checked_at']
    overlap=datetime.fromisoformat(previous).date()-timedelta(days=7)
    role='AI 大模型 开发 研发 后端 前端 全栈 测试 测开 QA SDET 评测 面经'
    domains=['nowcoder.com','xiaohongshu.com','maimai.cn']
    rotation=['zhihu.com','bilibili.com','mp.weixin.qq.com','juejin.cn','csdn.net','1point3acres.com','leetcode.com/discuss','reddit.com','github.com']
    start=today.toordinal()%len(rotation)
    domains += [rotation[(start+i)%len(rotation)] for i in range(3)]
    queries=[f'site:{domain} {role} after:{overlap.isoformat()}' for domain in domains]
    queries += ['AI平台 MLOps AI应用 大模型研发 面经 after:'+overlap.isoformat(),'vLLM SGLang 推理框架 学习 源码 GitHub', 'AI Infra Agent 测开 SDET 面经 2026']
    month = today.toordinal() % min(12, (today.year-2026)*12+today.month) + 1
    queries += [f'site:nowcoder.com "2026 年 {month} 月" {term} 面经' for term in ("大模型算法", "AI 测试开发", "AI Infra", "Agent 开发")]
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        results=list(pool.map(search,[(engine,q) for q in queries for engine in ['bing','duckduckgo']]))
    out={'checked_at':today.isoformat(),'previous_success':previous,'overlap_start':overlap.isoformat(),'historical_start':'2026-01-01','results':results}
    (ROOT/'.pipeline').mkdir(exist_ok=True)
    (ROOT/'.pipeline/discovery.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'queries':len(results),'failures':sum(x['status']=='failed' for x in results)},ensure_ascii=False))
if __name__=='__main__':main()
