# 研学实践报告生成 Skill

> 一个基于 SKILL.md 标准的 AI Skill，用于自动生成中文 Word 研学实践报告。

## 项目概述

本 Skill 让 AI 能够根据用户提供的学生信息和研学活动信息，自动生成一份格式规范、内容完整、符合学校要求的 Word 研学实践报告（.docx）。用户只需提供基本信息，AI 即可完成全部工作。

## Skill 核心能力

| 功能 | 说明 |
|------|------|
| 触发条件 | 用户说"生成研学报告"等 6 种短语时自动启用 |
| 前置检查 | 7 项必填信息逐一确认，含验证规则 |
| 类别匹配 | 9 个研学类别 × 对应报告风格，关键词自动匹配 |
| 质量规则 | 正文 ≥1500 字，6 章完整结构 |
| 边界处理 | 缺省信息自动掩码替代 |
| 文件输出 | 一键生成规范的 .docx 文件 |

## 仓库结构

```
research-report-skill/
├── SKILL.md                 # Skill 核心文件（主文件）
├── README.md                # 本文件
├── scripts/
│   └── generate_report.py   # Python 报告生成脚本
├── tests/
│   ├── test_example1.json   # 测试用例 1（红韵寻踪）
│   ├── test_example2.json   # 测试用例 2（智探行业）
│   └── TEST_LOG.md          # 测试记录
├── references/
│   ├── 项目任务书.pdf        # 原项目任务书
│   └── 报告模板.docx         # Word 模板文件
└── 第四类任务Skill_项目报告.docx  # 本项目报告
```

## 使用方法

### 方法一：AI 助手直接使用（推荐）

向支持 SKILL.md 的 AI 助手（如 Claude Code、Codex CLI）发送：
```
@research-report-generator 帮我生成一份研学报告
```
然后按提示提供你的信息即可。

### 方法二：Python 脚本独立运行

```bash
cd scripts/
python generate_report.py
```

## 测试

本 Skill 已通过两组测试用例验证：

1. **测试 1（红韵寻踪）**：谢曦安 / 2025311882 / 智251 / 北大红楼 / 4月27-28日 → ✅ 通过
2. **测试 2（智探行业）**：张三 / 2024123456 / 软241 / 腾讯 / 7月15日 → ✅ 通过

详细测试记录见 `tests/TEST_LOG.md`。

## 依赖

- Python 3.6+
- Word 模板文件（`references/报告模板.docx`）

## 许可

MIT License

## 致谢

- 参考 [Anthropic/skills](https://github.com/anthropics/skills) 官方技能库
- 参考 [Vercel Labs/agent-skills](https://github.com/vercel-labs/agent-skills) 高星标技能
- 灵感来自 [SkillsMP](https://skillsmp.com) 技能市场
