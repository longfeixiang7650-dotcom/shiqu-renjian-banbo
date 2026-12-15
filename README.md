# 拾取人间的斑驳

> 拾取人间散落的句子。

一个中文金句语料库，收录 **4411 句**网络公开金句，按 12 个主题分类整理，供写作、文案、学习、开发取用。

## 数据规模

| 分类 | 句数 |
| --- | --- |
| 爱情 · 情话 | 833 |
| 古诗词 | 735 |
| 温柔 · 治愈 | 664 |
| 励志 · 少年 | 457 |
| 网易云热评 | 350 |
| 悲伤 · 遗憾 | 281 |
| 其他 | 255 |
| 文艺 · 干净 | 230 |
| 个性签名 | 187 |
| 惊艳 · 震撼 | 174 |
| 作文素材 | 134 |
| 节日 · 仪式 | 111 |

**总计 4411 句**

## 数据格式

每条金句包含三个字段：

```json
{
  "text": "句子内容",
  "source": "出处/作者",
  "category": "分类"
}
```

提供两种格式：

- `data/sentences.json` — JSON 数组，方便程序直接读取
- `data/sentences.jsonl` — 每行一条 JSON，方便流式处理

## 使用方式

### 直接下载

```bash
git clone https://github.com/longfeixiang7650-dotcom/shiqu-renjian-banbo.git
```

读取 `data/sentences.json` 即可。

### 在线调用（无需下载）

```bash
curl https://raw.githubusercontent.com/longfeixiang7650-dotcom/shiqu-renjian-banbo/main/data/sentences.json
```

## 在线预览

完整可视化金句集（双击句子即可复制）：

🔗 https://longfeixiang7650-dotcom.github.io/shiqu-renjian-banbo/

## 说明

- 本项目定位为**语料库 / 数据集**，内容均为网络公开金句，整理收录，仅供学习、写作、文案参考。
- 若某句涉及版权问题，请联系删除。

## 许可

[MIT License](LICENSE) — 可自由使用，注明出处即可。
