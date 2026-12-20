"""Fetch public merged PRs and update the profile only after complete validation."""
import argparse
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

from render_contributions import render

USERNAME = 'embrace897'
QUERY = f'is:pr is:merged is:public author:{USERNAME} -user:{USERNAME}'
TZ = timezone(timedelta(hours=8))


def api(path):
    token = os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN')
    headers = {'Accept': 'application/vnd.github+json', 'User-Agent': 'embrace897-profile-refresh'}
    if token:
        headers['Authorization'] = f'Bearer {token}'
    request = urllib.request.Request('https://api.github.com/' + path, headers=headers)
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=40) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            if error.code not in (403, 429, 500, 502, 503, 504) or attempt == 2:
                raise RuntimeError(f'GitHub API failed with HTTP {error.code}') from None
            time.sleep(min(60, max(3, int(error.headers.get('Retry-After', '10')))))
        except (urllib.error.URLError, TimeoutError):
            if attempt == 2:
                raise RuntimeError('GitHub API connection failed') from None
            time.sleep(3 * (attempt + 1))


def search(query, page=1, per_page=100):
    time.sleep(2.1)
    result = api('search/issues?' + urllib.parse.urlencode({
        'q': query, 'page': page, 'per_page': per_page, 'sort': 'created', 'order': 'asc'}))
    if result.get('incomplete_results') is not False or result['total_count'] > 1000:
        raise ValueError('Search is incomplete or exceeds the 1000-result API limit')
    return result


def fetch():
    first = search(QUERY)
    items = list(first['items'])
    for page in range(2, (first['total_count'] + 99) // 100 + 1):
        result = search(QUERY, page)
        if result['total_count'] != first['total_count']:
            raise ValueError('Search changed during pagination')
        items.extend(result['items'])
    if len(items) != first['total_count'] or len({i['id'] for i in items}) != len(items):
        raise ValueError('Missing or duplicate search results')
    counts = Counter(i['repository_url'].split('/repos/')[1] for i in items)
    repos = []
    for name, count in sorted(counts.items()):
        repo = api('repos/' + name)
        exact = search(QUERY + ' repo:' + name, per_page=1)
        if repo['private'] or name.split('/')[0].lower() == USERNAME.lower() or exact['total_count'] != count:
            raise ValueError('Repository visibility or count mismatch')
        repos.append({'name': name, 'count': count, 'stars': repo['stargazers_count']})
    prs = []
    for item in items:
        name = item['repository_url'].split('/repos/')[1]
        p = api(f'repos/{name}/pulls/{item["number"]}')
        if p['user']['login'].lower() != USERNAME.lower() or not p['merged_at'] or p['base']['repo']['private']:
            raise ValueError('PR author, visibility, or merge mismatch')
        prs.append({'repo': name, 'title': p['title'], 'url': p['html_url'],
                    'merged_at': p['merged_at'], 'additions': p['additions'],
                    'deletions': p['deletions'], 'files': p['changed_files']})
    return {'username': USERNAME, 'visibility': 'public', 'scope': QUERY,
            'total': len(prs), 'repos': repos, 'prs': sorted(prs, key=lambda p: p['url'])}


def replace_section(readme, name, content):
    begin, end = f'<!-- {name}:BEGIN -->', f'<!-- {name}:END -->'
    if readme.count(begin) != 1 or readme.count(end) != 1 or readme.index(begin) > readme.index(end):
        raise ValueError(f'Invalid {name} markers')
    start, finish = readme.index(begin) + len(begin), readme.index(end)
    return readme[:start] + '\n' + content.strip() + '\n' + readme[finish:]


def update(root, data, refreshed_at=None):
    if data['username'] != USERNAME or data['visibility'] != 'public' or data['scope'] != QUERY:
        raise ValueError('Snapshot scope mismatch')
    if data['total'] != len(data['prs']) or sum(r['count'] for r in data['repos']) != data['total']:
        raise ValueError('Snapshot count mismatch')
    snapshot = root / 'data/contributions.json'
    previous = json.loads(snapshot.read_text(encoding='utf-8')) if snapshot.exists() else {}
    comparable = {k: v for k, v in previous.items() if k != 'verified_at'}
    readme_path = root / 'README.md'
    readme = readme_path.read_text(encoding='utf-8')
    data = dict(data, verified_at=previous.get('verified_at', datetime.now(TZ).date().isoformat()))
    if comparable != {k: v for k, v in data.items() if k != 'verified_at'}:
        data['verified_at'] = datetime.now(TZ).date().isoformat()
    files, sections = render(data)
    refreshed_at = refreshed_at or datetime.now(TZ)
    workflow_url = 'https://github.com/embrace897/embrace897/actions/workflows/update-contributions.yml'
    run_id = os.environ.get('GITHUB_RUN_ID', '')
    run_url = f'https://github.com/embrace897/embrace897/actions/runs/{run_id}' if run_id.isdigit() else workflow_url
    stamp = refreshed_at.astimezone(TZ).strftime('%Y-%m-%d %H:%M:%S')
    sections['REFRESH'] = (
        f'[![每日自动刷新]({workflow_url}/badge.svg?branch=main)]({workflow_url})\n\n'
        f'最近刷新（北京时间）：**{stamp}** · [查看本次运行]({run_url})\n\n'
        f'最近数据变更：**{data["verified_at"]}** · 计划每天 **11:23** 自动核实'
    )
    for name, content in sections.items():
        readme = replace_section(readme, name, content)
    files['README.md'] = readme
    files['data/contributions.json'] = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
    # Validate all generated SVGs before writing any outputs. Git commits publish them together.
    import xml.etree.ElementTree as ET
    for name, content in files.items():
        if name.endswith('.svg'):
            ET.fromstring(content)
            if re.search(r'<(?:script|foreignObject)\b|(?:href|src)=[\"\']https?://', content):
                raise ValueError('Unsupported SVG content')
    changed = []
    for name, content in files.items():
        target = root / name
        if target.exists() and target.read_text(encoding='utf-8') == content:
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        temporary = target.with_suffix(target.suffix + '.tmp')
        temporary.write_text(content, encoding='utf-8')
        temporary.replace(target)
        changed.append(name)
    print(f'Verified {data["total"]} public merged PRs in {len(data["repos"])} repositories; changed {len(changed)} files')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--snapshot', type=Path, help='Explicit offline input for validation')
    args = parser.parse_args()
    update(args.root, json.loads(args.snapshot.read_text(encoding='utf-8')) if args.snapshot else fetch())