"""Keep model execution separate from the privileged publisher; reject stale bases."""
import argparse
from collections import Counter
from datetime import datetime
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
from zoneinfo import ZoneInfo
import update
ROOT=Path(__file__).resolve().parents[1]
FILES=['data/interviews.json','data/topics.json','data/resources.json','data/update-status.json','data/backfill-status.json']
PAYLOAD=ROOT/'.pipeline/payload'
def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT).decode().strip()
def today():return datetime.now(ZoneInfo('Asia/Shanghai')).date().isoformat()
def check():
    interviews=update.read('data/interviews.json');update.validate(update.read('data/resources.json'),interviews)
    previous=json.loads(subprocess.check_output(['git','show','HEAD:data/interviews.json'],cwd=ROOT))
    old_ids={x['id'] for x in previous};ids=[x['id'] for x in interviews]
    if not old_ids <= set(ids) or len(ids)!=len(set(ids)):raise ValueError('Existing IDs removed or duplicate IDs')
    seen=set()
    for item in interviews:
        if 'original_url' not in item or not item.get('classification_basis'):raise ValueError('Missing provenance/classification')
        key=update.clean_url(item.get('original_url') or item['url']).replace('https://api-cdn.nowcoder.com/','https://www.nowcoder.com/')
        if key in seen and not item.get('duplicate_of'):raise ValueError('Unmarked duplicate original')
        seen.add(key)
        if item.get('coverage_date') and not item.get('date_evidence'):raise ValueError('Missing date evidence')
    status=update.read('data/update-status.json');backfill=update.read('data/backfill-status.json')
    if status.get('checked_at')!=today() or backfill.get('window_end')!=today():raise ValueError('Missing current check/window')
    if status.get('run_outcome') not in ('completed','partial'):raise ValueError('Search incomplete; refusing publication as success')
    if not status.get('search_observations'):raise ValueError('Missing actual search observations')
    added=[x for x in interviews if x['id'] not in old_ids]
    status.update(added=len(added),total_interview_sources=len(interviews),added_by_role=dict(Counter(x['role'] for x in added)),added_by_primary_direction=dict(Counter(x['track'] for x in added)),added_by_direction=dict(Counter(d for x in added for d in x['directions'])))
    status['scheduled_search'].update(runner='github-actions',enabled=True)
    update.write('data/update-status.json',json.dumps(status,ensure_ascii=False,indent=2)+'\n')
    return interviews

def main():
    parser=argparse.ArgumentParser();parser.add_argument('command',choices=['export','import','verify']);args=parser.parse_args()
    if args.command=='export':
        check();PAYLOAD.mkdir(parents=True,exist_ok=True);manifest={'base_sha':git('rev-parse','HEAD'),'sha256':{}}
        for name in FILES:
            target=PAYLOAD/name;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/name,target)
            manifest['sha256'][name]=hashlib.sha256(target.read_bytes()).hexdigest()
        (PAYLOAD/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    elif args.command=='import':
        manifest=json.loads((PAYLOAD/'manifest.json').read_text())
        if git('rev-parse','HEAD')!=manifest['base_sha']:raise ValueError('main changed after research. Rerun workflow; no concurrent edits overwritten.')
        if set(manifest['sha256'])!=set(FILES):raise ValueError('Unexpected payload path')
        # Validate all files before changing any repository data.
        for name in FILES:
            source=PAYLOAD/name
            if source.is_symlink() or hashlib.sha256(source.read_bytes()).hexdigest()!=manifest['sha256'][name]:raise ValueError('Invalid payload')
            json.loads(source.read_text())
        for name in FILES:shutil.copyfile(PAYLOAD/name,ROOT/name)
        check()
    else:
        interviews=check();status=update.read('data/update-status.json');old={x['topic_id']:x['source_count'] for x in json.loads(subprocess.check_output(['git','show','HEAD:data/topic-statistics.json'],cwd=ROOT))}
        status['topic_changes']=[dict(topic_id=x['topic_id'],source_count=x['source_count'],delta=x['source_count']-old.get(x['topic_id'],0)) for x in update.read('data/topic-statistics.json')]
        status['coverage']={'coverage_months':dict(sorted(Counter(x['coverage_date'][:7] for x in update.eligible(interviews)).items())),'known_companies':len({x['company_key'] for x in interviews if x['company']!='公司未注明'}),'unknown_date_sources':sum(not x.get('coverage_date') for x in interviews)}
        update.write('data/update-status.json',json.dumps(status,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':main()
