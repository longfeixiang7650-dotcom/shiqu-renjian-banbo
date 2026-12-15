#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 data/sentences.jsonl 生成 data/sentences.json（JSON 数组格式）。

用法：
    python3 scripts/build_data.py
"""
import json, os
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JSONL = os.path.join(BASE, 'data', 'sentences.jsonl')
OUT_JSON = os.path.join(BASE, 'data', 'sentences.json')


def main():
    items = []
    with open(JSONL, encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line:
                items.append(json.loads(line))

    with open(OUT_JSON, 'w', encoding='utf-8') as f:
        json.dump(items, f, ensure_ascii=False, indent=1)

    cnt = Counter(it['category'] for it in items)
    print(f'共 {len(items)} 句，已生成 data/sentences.json')
    print('分类分布：')
    for k, v in sorted(cnt.items(), key=lambda x: -x[1]):
        print(f'  {k}: {v}')


if __name__ == '__main__':
    main()
