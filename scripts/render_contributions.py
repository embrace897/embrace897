"""Render the existing dark profile style without changing handwritten sections."""
import html
from collections import Counter
from datetime import datetime, timedelta, timezone

TZ = timezone(timedelta(hours=8))
COLORS = ['#60a5fa', '#22d3ee', '#a78bfa', '#f472b6', '#34d399', '#fbbf24', '#94a3b8']


def local_date(value):
    return datetime.fromisoformat(value.replace('Z', '+00:00')).astimezone(TZ)


def kind(pr):
    title = pr['title'].lower()
    if title.startswith('test'):
        return '测试'
    if title.startswith('feat'):
        return '功能'
    if title.startswith('docs') or pr['repo'].endswith('vscode-docs'):
        return '文档'
    if title.startswith('fix'):
        return '修复'
    return '其他'


def text(x, y, value, size=18, fill='#e6edf3', weight='400', anchor='start'):
    return f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{html.escape(str(value))}</text>'


def svg(height, content, label):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{height}" viewBox="0 0 1000 {height}" role="img" aria-label="{html.escape(label)}"><title>{html.escape(label)}</title><g font-family="Segoe UI,Microsoft YaHei,sans-serif">{content}</g></svg>'


def table(prs):
    rows = ['| 合并（UTC+8） | 仓库 | PR | 类型 | 增 / 删 | 文件 |',
            '| --- | --- | --- | --- | ---: | ---: |']
    for p in prs:
        title = html.escape(p['title']).replace('|', '&#124;').replace('\n', ' ').replace('\r', ' ')
        date = local_date(p['merged_at']).strftime('%Y-%m-%d')
        number = p['url'].split('/')[-1]
        rows.append(f'| {date} | {p["repo"]} | [#{number} · {title}]({p["url"]}) | `{kind(p)}` | +{p["additions"]} / −{p["deletions"]} | {p["files"]} |')
    return '\n'.join(rows)


def render(data):
    prs = sorted(data['prs'], key=lambda p: (p['merged_at'], p['url']), reverse=True)
    repos = sorted(data['repos'], key=lambda r: (-r['stars'], r['name']))
    counts = Counter(kind(p) for p in prs)
    stats = ''
    for i, (number, label) in enumerate([(len(prs), 'MERGED PRs'), (len(repos), 'PUBLIC REPOS'), (counts['修复'], 'FIXES'), (counts['测试'], 'TEST PRs')]):
        x = 253 * i
        stats += f'<rect x="{x+1}" y="1" width="240" height="122" rx="14" fill="#101826" stroke="#26364c"/>'
        stats += text(x+22, 60, number, 40, COLORS[i], '700') + text(x+22, 96, label, 15, '#a5b4c7', '600')
    shown = sorted(repos, key=lambda r: (-r['count'], r['name']))[:10]
    height = max(500, 170 + len(shown)*48)
    chart = f'<rect x="1" y="1" width="998" height="{height-2}" rx="16" fill="#0d1522" stroke="#26364c"/>'
    chart += text(30, 43, '贡献分布', 23, weight='700') + text(30, 70, '按已合并 PR 数 · 最多展示 10 个仓库', 16, '#94a3b8')
    for i, r in enumerate(shown):
        y = 107+i*48
        name = r['name'] if len(r['name']) <= 44 else r['name'][:41] + '…'
        color = COLORS[i % len(COLORS)]
        chart += text(30, y, name, 16) + text(551, y, r['count'], 17, color, '700', 'end')
        chart += f'<rect x="30" y="{y+10}" width="522" height="6" rx="3" fill="#1e293b"/><rect x="30" y="{y+10}" width="{522*r["count"]/max(1,len(prs)):.2f}" height="6" rx="3" fill="{color}"/>'
    chart += f'<path d="M583 32v{height-79}" stroke="#26364c"/>'
    chart += text(620, 43, '合并轨迹', 23, weight='700') + text(620, 70, '最近 6 个活跃月份 · 北京时间', 16, '#94a3b8')
    months = Counter(local_date(p['merged_at']).strftime('%Y-%m') for p in prs)
    shown_months = sorted(months.items())[-6:]
    for i, (month, n) in enumerate(shown_months):
        gap = 340/max(1, len(shown_months))
        x, width = 620+i*gap, min(58, gap-12)
        bar_height = 150*n/max(months.values())
        chart += f'<rect x="{x}" y="{306-bar_height}" width="{width}" height="{bar_height}" rx="6" fill="{COLORS[i]}"/>'
        chart += text(x+width/2, 294-bar_height, n, 20, weight='700', anchor='middle')
        chart += text(x+width/2, 337, month, 12, '#94a3b8', anchor='middle')
    latest = local_date(prs[0]['merged_at']).date().isoformat() if prs else '暂无合并'
    chart += text(620, 388, '最近合并', 16, '#94a3b8') + text(620, 422, latest, 19, '#67e8f9')
    chart += f'<path d="M30 {height-46}h940" stroke="#26364c"/>'
    chart += text(30, height-18, f'GitHub API · 数据变更 {data["verified_at"]} · 每日自动核实', 15, '#94a3b8')
    overview = '## 公开贡献\n\n<p><img src="./assets/refit-chart.svg" width="100%" alt="公开已合并 PR 的仓库分布和按月合并趋势" /></p>\n\n'
    overview += '| 仓库 | 已合并 PR | 仓库 Stars |\n| --- | ---: | ---: |\n'
    overview += '\n'.join(f'| [{r["name"]}](https://github.com/{r["name"]}) | {r["count"]} | {r["stars"]:,} |' for r in repos)
    by_stars = sorted(prs, key=lambda p: (-next(r['stars'] for r in repos if r['name']==p['repo']), p['repo'], p['merged_at']))
    recent = '## 最近合并\n\n' + table(prs[:8])
    recent += f'\n\n<details>\n<summary>展开全部 {len(prs)} 个已合并 PR</summary>\n\n' + table(by_stars) + '\n\n</details>\n\n'
    recent += '<details>\n<summary>数据与贡献说明</summary>\n\n'
    recent += f'每日北京时间 11:23 由 GitHub Actions 自动核实，最近一次数据变更为 {data["verified_at"]}。统计数据未变时保留数据变更日期，每次成功核实都会更新主页刷新时间。'
    recent += f'查询为 `{data["scope"]}`，逐仓库核实计数。按账号命名空间排除本人名下仓库，组织归属未经判定。Stars 反映仓库关注度，行数为 PR 差异总量。类型依据 PR 标题及文档仓库分类。代表性修复根据原 PR 说明整理，部分贡献使用 AI 辅助实现与验证。\n\n[查看刷新记录](https://github.com/embrace897/embrace897/actions/workflows/update-contributions.yml)\n\n</details>'
    files = {'assets/refit-stats.svg': svg(125, stats, f'{len(prs)} public merged PRs across {len(repos)} repositories'),
             'assets/refit-chart.svg': svg(height, chart, '公开贡献分布与月度合并趋势')}
    return files, {'CONTRIB': overview, 'PRS': recent}