#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成电子书（Markdown 源 + 单文件 HTML）。

v2 调整：
  1. 表头（品牌 + 12章导航）position:sticky 固定，跳转后仍可见
  2. 卡片内文字双击复制（句子双击复制句子，出处双击复制出处，带 toast 提示）
"""
import json, os
from collections import Counter, defaultdict

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_JSONL = os.path.join(BASE, 'data', 'sentences.jsonl')
OUT_HTML = os.path.join(BASE, 'docs', 'index.html')

CATEGORIES_ORDER = [
    ('爱情', '一、爱情 · 情话'),
    ('温柔治愈', '二、温柔 · 治愈'),
    ('惊艳震撼', '三、惊艳 · 震撼'),
    ('悲伤遗憾', '四、悲伤 · 遗憾'),
    ('古诗词', '五、古诗词'),
    ('励志少年', '六、励志 · 少年'),
    ('个性签名', '七、个性签名'),
    ('节日仪式', '八、节日 · 仪式'),
    ('网易云热评', '九、网易云热评'),
    ('文艺干净', '十、文艺 · 干净'),
    ('作文素材', '十一、作文素材'),
    ('其他', '十二、其他'),
]

def load():
    path = DATA_JSONL
    if not os.path.exists(path):
        raise FileNotFoundError('找不到 data/sentences.jsonl，请先准备数据')
    items = []
    with open(path, encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            items.append(json.loads(line))
    return items

def esc(s):
    return (s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))

def gen_html(items):
    grouped = defaultdict(list)
    for it in items:
        grouped[it['category']].append(it)

    nav_items = []
    for cat, title in CATEGORIES_ORDER:
        sents = grouped.get(cat, [])
        if sents:
            nav_items.append((cat, title, len(sents)))

    nav_html = ''.join(
        f'<a href="#c{cat}">{title}</a>'
        for cat, title, cnt in nav_items
    )

    sections = []
    for cat, title in CATEGORIES_ORDER:
        sents = grouped.get(cat, [])
        if not sents:
            continue
        cards = []
        for s in sents:
            text = esc(s['text'].strip())
            src = esc(s.get('source', '').strip())
            src_html = f'<div class="src">{src}</div>' if src else ''
            cards.append(f'<div class="card"><div class="text">{text}</div>{src_html}</div>')
        sections.append(
            f'<section id="c{cat}"><h2>{title} <span class="cnt">{len(sents)}</span></h2>'
            f'<div class="grid">{"".join(cards)}</div></section>'
        )

    html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<title>拾取人间的斑驳 · 金句集</title>
<style>
  :root {{ --bg: #faf7f2; --card: #ffffff; --ink: #2c2a26; --muted: #9a938a; --accent: #b8956a; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html {{ scroll-behavior: smooth; }}
  body {{ background: var(--bg); color: var(--ink); font-family: "Songti SC","Noto Serif SC",serif; }}
  /* 固定表头 */
  header {{ position: sticky; top: 0; z-index: 100; background: rgba(250,247,242,0.96); backdrop-filter: blur(6px); border-bottom: 1px solid #e8e2d8; padding: 16px 24px; text-align: center; }}
  header h1 {{ font-size: 22px; letter-spacing: 4px; font-weight: 500; }}
  header p {{ color: var(--muted); margin-top: 4px; font-size: 12px; }}
  nav {{ display: flex; flex-wrap: wrap; gap: 8px; justify-content: center; margin-top: 12px; }}
  nav a {{ color: var(--accent); text-decoration: none; font-size: 13px; padding: 5px 12px; border: 1px solid #e0d5c4; border-radius: 20px; background: #fff; }}
  nav a:hover {{ background: #f0e8da; }}
  section {{ padding: 24px 32px; max-width: 960px; margin: 0 auto; scroll-margin-top: 150px; }}
  section h2 {{ font-size: 20px; letter-spacing: 2px; font-weight: 500; margin-bottom: 16px; color: #6b5d49; scroll-margin-top: 150px; }}
  .cnt {{ font-size: 13px; color: var(--muted); font-weight: 400; margin-left: 8px; }}
  .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(240px, 1fr)); gap: 16px; }}
  .card {{ background: var(--card); padding: 28px 24px; border-radius: 8px; box-shadow: 0 1px 4px rgba(0,0,0,0.04); display: flex; flex-direction: column; justify-content: space-between; min-height: 140px; cursor: pointer; transition: box-shadow .15s; }}
  .card:hover {{ box-shadow: 0 4px 12px rgba(0,0,0,0.08); }}
  .text {{ font-size: 16px; line-height: 1.8; user-select: text; }}
  .src {{ margin-top: 16px; font-size: 12px; color: var(--muted); text-align: right; user-select: text; }}
  /* toast 提示 */
  #toast {{ position: fixed; left: 50%; bottom: 48px; transform: translateX(-50%) translateY(20px); background: rgba(44,42,38,0.92); color: #fff; padding: 10px 20px; border-radius: 24px; font-size: 14px; opacity: 0; pointer-events: none; transition: all .25s; z-index: 200; }}
  #toast.show {{ opacity: 1; transform: translateX(-50%) translateY(0); }}
  @media (max-width: 600px) {{
    header {{ padding: 10px 14px 8px; }}
    header h1 {{ font-size: 18px; letter-spacing: 2px; }}
    header p {{ font-size: 11px; margin-top: 2px; }}
    nav {{ flex-wrap: nowrap; overflow-x: auto; justify-content: flex-start; gap: 6px; margin-top: 8px; padding-bottom: 2px; -webkit-overflow-scrolling: touch; }}
    nav a {{ flex: 0 0 auto; font-size: 12px; padding: 4px 10px; white-space: nowrap; }}
    nav::-webkit-scrollbar {{ display: none; }}
    section {{ padding: 18px 16px; scroll-margin-top: 105px; }}
    section h2 {{ font-size: 18px; letter-spacing: 1px; scroll-margin-top: 105px; }}
    .grid {{ grid-template-columns: 1fr; gap: 12px; }}
    .card {{ padding: 20px 18px; min-height: 96px; }}
    .text {{ font-size: 15.5px; line-height: 1.75; }}
    #toast {{ bottom: 24px; font-size: 13px; padding: 8px 16px; }}
  }}
</style>
</head>
<body>
<header>
  <h1>拾取人间的斑驳</h1>
  <p>拾取人间散落的句子 · 共 {len(items)} 句 · 双击句子可复制</p>
  <nav>{nav_html}</nav>
</header>
{"".join(sections)}
<div id="toast"></div>
<script>
(function(){{
  var toast = document.getElementById('toast');
  var timer = null;
  function show(msg){{
    toast.textContent = msg;
    toast.classList.add('show');
    if (timer) clearTimeout(timer);
    timer = setTimeout(function(){{ toast.classList.remove('show'); }}, 1400);
  }}
  function copyText(t){{
    // 优先用 execCommand（file:// 协议、飞书内置浏览器兼容性最好）
    var ta = document.createElement('textarea');
    ta.value = t; ta.style.position = 'fixed'; ta.style.opacity = '0';
    document.body.appendChild(ta); ta.select();
    var done = false;
    try {{ done = document.execCommand('copy'); }} catch(e){{ done = false; }}
    document.body.removeChild(ta);
    if (done) {{ show('已复制 ✓'); return; }}
    // 后备：clipboard API（需 https/localhost）
    if (navigator.clipboard && navigator.clipboard.writeText) {{
      navigator.clipboard.writeText(t).then(function(){{ show('已复制 ✓'); }}).catch(function(){{ show('复制失败，请长按选择复制'); }});
    }} else {{
      show('复制失败，请长按选择复制');
    }}
  }}
  function copyFrom(el){{
    var srcEl = el.closest('.src');
    if (srcEl) {{ copyText(srcEl.textContent.trim()); }}
    else {{
      var card = el.closest('.card');
      var textEl = card ? card.querySelector('.text') : null;
      if (textEl) copyText(textEl.textContent.trim());
    }}
  }}
  // 事件委托：双击卡片任意位置复制（不依赖 DOM 就绪时机）
  document.addEventListener('dblclick', function(e){{
    if (e.target && e.target.closest('.card')) copyFrom(e.target);
  }});
}})();
</script>
</body>
</html>'''
    return html

def main():
    items = load()
    print(f'载入 {len(items)} 句')

    cnt = Counter(it['category'] for it in items)
    print('\n=== 分类分布 ===')
    for cat, title in CATEGORIES_ORDER:
        print(f'  {title}: {cnt.get(cat, 0)}')

    html = gen_html(items)
    with open(OUT_HTML, 'w', encoding='utf-8') as f:
        f.write(html)
    print('\n已生成 docs/index.html')

if __name__ == '__main__':
    main()
