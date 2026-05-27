# GitHub 高星标 Skill 对比分析报告

> 调研时间：2026年5月27日
> 调研人：谢曦安
> 用途：人工智能通识课 · 第四类任务 Skill（研学报告生成 Skill）参考

---

## 一、调研概览

本文档对 GitHub 上 4 个高星标/高安装量 Skill 项目进行深度对比分析，重点考察其 SKILL.md 的结构设计、触发条件设置、执行步骤拆分、规则组织方式等，为设计高质量的 SKILL.md 提供参考。

| 排名 | 技能名称 | 来源仓库 | 核心用途 | 安装量 |
|:---:|:---------|:---------|:---------|:------:|
| 1 | **react-best-practices** | `vercel-labs/agent-skills` | React/Next.js 性能优化（70条规则） | 51.3K |
| 2 | **web-design-guidelines** | `vercel-labs/agent-skills` | Web UI/UX 设计规范审计 | 38.9K |
| 3 | **remotion-best-practices** | `remotion-dev/skills` | Remotion 视频创作最佳实践 | 35.4K |
| 4 | **skill-creator** | `anthropics/skills` | 创建/优化/评估自定义 Skill（元技能） | 7.5K |

---

## 二、逐个深度分析

### 2.1 react-best-practices（Vercel Labs · 51.3K 安装量）

#### SKILL.md 结构
```yaml
---
name: react-best-practices   # 技能名称（简短明了）
description: React and Next.js performance optimization guidelines from Vercel Engineering. This skill should be used when...
author: vercel
version: 1.0.0
---
```

#### 触发条件
```
- 编写新的 React 组件或 Next.js 页面
- 实现数据获取（客户端或服务端）
- 审查代码性能问题
- 重构现有 React/Next.js 代码
- 优化包体积或加载时间
```

#### 步骤拆分方式
**采用"优先级分类 + 规则表格"结构**，70条规则按影响程度分为8级：

| 优先级 | 类别 | 影响等级 | 规则数 |
|--------|------|---------|:------:|
| P1 | 消除瀑布流请求 | 🔴 CRITICAL | 6 |
| P2 | 包体积优化 | 🔴 CRITICAL | 6 |
| P3 | 服务端性能 | 🟠 HIGH | 10 |
| P4 | 客户端数据获取 | 🟡 MEDIUM-HIGH | 4 |
| P5 | 重渲染优化 | 🟢 MEDIUM | 15 |
| P6 | 渲染性能 | 🟢 MEDIUM | 11 |
| P7 | JavaScript 性能 | 🔵 LOW-MEDIUM | 14 |
| P8 | 高级模式 | ⚪ LOW | 4 |

每条规则单独成文件（`rules/async-parallel.md`），包含：
1. 为什么重要
2. ❌ 错误代码示例 + 解释
3. ✅ 正确代码示例 + 解释
4. 额外上下文和参考

#### 核心特点
- **规则之间无冗余**：每条规则聚焦一个模式，互不重叠
- **可执行性强**：每条规则都附带可直接使用的代码
- **优先级明确**：开发者知道先改什么后改什么
- **渐进式加载**：SKILL.md 是指南总览，细节放在独立规则文件中

---

### 2.2 web-design-guidelines（Vercel Labs · 38.9K 安装量）

#### SKILL.md 结构
```yaml
---
name: web-design-guidelines
description: Review UI code for Web Interface Guidelines compliance. Use when asked to "review my UI", "check accessibility"...
metadata:
  author: vercel
  version: "1.0.0"
  argument-hint: <file-or-pattern>
---
```

#### 触发条件
```
- "review my UI"
- "check accessibility"
- "audit design"
- "review UX"
- "check my site against best practices"
```

#### 步骤拆分方式
**极简4步流程**：

```
1. Fetch → 从外部URL动态获取最新指南
2. Read  → 读取指定文件（或提示用户提供）
3. Check → 将获取到的规则应用到文件
4. Output → 以 terse file:line 格式输出审计结果
```

#### 核心特点
- **极简SKILL.md**：本体只有约20行，规则存储在外部仓库
- **动态加载**：规则可独立更新，无需修改 SKILL.md 本身
- **输出格式明确**：指定了 `file:line` 的精确输出格式
- **成功/失败示例**：在外部指南中提供了充分的代码示例

#### 优劣分析
| 优点 | 缺点 |
|------|------|
| 规则与技能分离，更新灵活 | 依赖外部服务可用性 |
| SKILL.md 极其简洁 | 离线/内部网络不可用 |
| 触发条件具体明确 | 需要额外网络请求 |

---

### 2.3 remotion-best-practices（Remotion · 35.4K 安装量）

#### SKILL.md 结构
```yaml
---
name: remotion-best-practices
description: Best practices for Remotion - Video creation in React
metadata:
  tags: remotion, video, react, animation, composition
---
```

#### 触发条件
```
Use this skill whenever you are dealing with Remotion code to obtain the domain-specific knowledge.
```
（单一触发条件，但覆盖所有 Remotion 相关场景）

#### 步骤拆分方式
**非结构化但高度组织化** —— 没有明确的"步骤1/2/3"，而是按**主题域**组织：

**主体部分（内联规则）**：
- 新项目搭建
- 视频设计基础（动画、资产、序列）
- 渲染检查
- 强制规则（CSS过渡禁止、Tailwind动画禁止）

**分支规则（外部链接）**：
通过 `## 标题` + `See [rules/xxx.md]` 方式引用20+个独立规则文件：
- 字幕、FFmpeg、音频可视化、音效、3D内容
- Google字体、本地字体、GIF、Lottie动画
- TailwindCSS、文字动画、过渡效果、透明视频、修剪
- 参数化视频、地图、配音

#### 核心特点
- **强制规则明确标记**：用 "FORBIDDEN" 关键词标记不可做的操作
- **代码示例密集**：几乎每条规则都附带完整的 TSX 代码块
- **渐进式展开**：SKILL.md 提供概览，细节被拆分到独立的 rules/ 目录
- **按主题而非步骤组织**：更适合"知识参考"型 skill

---

### 2.4 skill-creator（Anthropic · 7.5K 安装量）

#### SKILL.md 结构
```yaml
---
name: skill-creator
description: Create new skills, modify and improve existing skills, and measure skill performance. Use when users want to create a skill from scratch...
---
```

#### 触发条件
```
- 用户想从头创建一个 Skill
- 用户想编辑/优化已有 Skill
- 用户想运行评估测试 Skill 性能
- 用户想基准测试 Skill 性能并做方差分析
- 用户想优化 Skill 的描述以获得更好的触发精度
```

#### 步骤拆分方式
**最详尽的多阶段工作流**（5个核心阶段）：

```
阶段1：创建 Skill
  ├── 捕获意图 → 访谈研究 → 编写 SKILL.md → 创建测试用例
  └── Skill 写作指南（结构原则、渐进式披露、无惊讶原则）

阶段2：运行和评估测试用例
  ├── 同时启动 with-skill 和 baseline 子代理
  ├── 运行期间起草断言
  ├── 捕获时序数据
  └── 评分、聚合、启动查看器

阶段3：改进 Skill
  ├── 从反馈中泛化（避免过拟合）
  ├── 保持提示精简
  ├── 解释"为什么"
  └── 查找跨测试用例的重复工作

阶段4：高级功能
  ├── 盲对比系统
  └── 描述优化（生成触发评估、运行优化循环）

阶段5：打包和交付
  └── 打包 .skill 文件
```

#### 核心特点
- **最完整的 Skill 开发方法论**：涵盖了从构思到交付的全流程
- **强调测试驱动**：要求 with-skill / baseline 双轨对比
- **重视用户理解**：包含用户沟通指南、不同技术水平适配
- **测试与迭代**：给出了完整的测试用例格式、评分系统和迭代流程
- **工程化程度最高**：提供了 scripts/ 目录的自动化工具、agents/ 目录的评分代理

---

## 三、横向对比分析

### 3.1 结构维度对比

| 对比维度 | react-best-practices | web-design-guidelines | remotion-best-practices | skill-creator |
|---------|:-------------------:|:--------------------:|:----------------------:|:------------:|
| YAML 前置元数据 | ✅ name/description/author/version | ✅ name/description/metadata | ✅ name/description/metadata.tags | ✅ name/description |
| 触发条件列表 | ✅ 5条具体条件 | ✅ 5个触发短语 | ✅ 1条通用条件 | ✅ 5条场景描述 |
| 执行步骤编号 | ✅ 1-4步（非标准） | ✅ 1-4步 | ❌ 无编号（主题式组织） | ✅ 多阶段编号 |
| 代码示例 | ✅ 70个（规则文件内） | ❌ 外部文件 | ✅ 20+个（内联+子规则） | ✅ 多个完整示例 |
| 正反示例 | ✅ 错误/正确对比 | ❌ | ✅ FORBIDDEN 标记 | ❌ |
| 分支逻辑 | ❌ | ❌ 单一流程 | ❌ 主题式引用 | ✅ 多路径决策 |
| 错误处理 | ❌ | ❌ | ❌ | ✅ 多种场景 |
| 外部引用文件 | ✅ rules/ 目录 | ✅ 外部 URL | ✅ rules/ 目录 | ✅ scripts/ + agents/ + references/ |
| 输入输出示例 | ❌ | ❌ | ❌ | ✅ 完整测试用例格式 |

### 3.2 触发条件设计对比

| 维度 | react-best-practices | web-design-guidelines | remotion-best-practices | skill-creator |
|------|:-------------------:|:--------------------:|:----------------------:|:------------:|
| 条件数量 | 5 | 5 | 1 | 5 |
| 精确度 | 场景描述（高） | 触发短语（精准） | 通用描述（中） | 场景描述（高） |
| 样例 | "Writing new React components" | '"review my UI"' | "dealing with Remotion code" | "create a skill from scratch" |

### 3.3 步骤设计对比

| 维度 | react-best-practices | web-design-guidelines | remotion-best-practices | skill-creator |
|------|:-------------------:|:--------------------:|:----------------------:|:------------:|
| 步骤数 | 4 | 4 | 无明确步骤（主题式） | 5阶段 |
| 步骤粒度 | 粗粒度 | 粗粒度 | 中粒度（按主题） | 细粒度 |
| 子步骤 | ✅ 规则内部有 | ❌ | ✅ 每个主题下有 | ✅ 详细的子步骤 |
| 条件分支 | ❌ | ❌ | ✅ 根据主题跳转 | ✅ 多条件分支 |

### 3.4 共同最佳实践总结

综合4个高星标Skill的共性，可以提炼出 SKILL.md 设计的**最佳实践**：

| # | 最佳实践 | 说明 | 来源参考 |
|---|---------|------|---------|
| 1 | **YAML 前置元数据** | 至少包含 name 和 description | 4/4 全部使用 |
| 2 | **明确的触发条件** | 列出用户会用到的具体短语或场景 | 4/4 全部使用 |
| 3 | **渐进式披露** | SKILL.md 是索引，细节放独立规则文件 | react-best-practices, remotion, skill-creator |
| 4 | **代码示例驱动** | 每条规则附带可运行的代码示例 | react-best-practices, remotion |
| 5 | **正反示例对比** | 同时展示正确和错误的做法 | react-best-practices, remotion |
| 6 | **优先级排序** | 按重要性/影响程度排列规则 | react-best-practices |
| 7 | **边界条件处理** | 考虑异常情况和缺省值处理 | skill-creator |
| 8 | **测试用例** | 提供完整的输入输出示例验证 | skill-creator |

---

## 四、对本项目的启示

### 4.1 研学报告生成 Skill 可从高星标项目中借鉴的优点

| 借鉴来源 | 借鉴内容 | 如何在研学报告Skill中实现 |
|---------|---------|------------------------|
| react-best-practices | 优先级分类 | 按研学类别（9类）分类报告风格，不同类别不同侧重点 |
| react-best-practices | 正反示例 | 在规则中给出正确/错误的信息格式示例 |
| web-design-guidelines | 极简触发条件 | 提供6个口语化触发短语覆盖用户场景 |
| web-design-guidelines | 外部引用 | 可引用的独立规则文件（如错误处理、扩展功能） |
| remotion-best-practices | FORBIDDEN标记 | 明确禁止的操作（如口语化表达、AI痕迹） |
| remotion-best-practices | 代码示例密集 | 每条规则附带信息验证模式 |
| skill-creator | 前置检查 | 对必填信息先做完整性检查 |
| skill-creator | 错误处理 | 为5种异常场景设计处理策略 |
| skill-creator | 多阶段流程 | 5步执行流程：收集信息→模板匹配→正文生成→信息表→交付 |

### 4.2 研学报告Skill独特的创新点

与上述高星标Skill相比，本项目的研学报告生成Skill具有以下独特创新：

1. **输入验证机制**：高星标Skill大多假设用户已理解任务，本Skill增加了前置检查环节，确保所有必填信息齐全
2. **类别决策矩阵**：根据地点关键词自动匹配报告风格，实现了简单的条件分支逻辑
3. **边界条件处理**：手机号掩码、缺省值替代、学院推断等真实场景处理
4. **自动化交付**：结合Python脚本一键生成Word文档，实现端到端的自动化
5. **中文环境适配**：所有高星标Skill均为英文，本项目是中文研学报告场景

---

## 五、参考资料

1. Vercel Labs - agent-skills: https://github.com/vercel-labs/agent-skills
2. Remotion - skills: https://github.com/remotion-dev/skills
3. Anthropic - skills: https://github.com/anthropics/skills
4. SkillsMP 技能市场: https://skillsmp.com/zh
5. The Agent Skills Directory: https://agent-skills-directory.vercel.app
6. SkillHub 开源技能市场: https://github.com/BiglionX/SkillHub
