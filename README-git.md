# Obsidian知识图谱自动化生成器

🚀 一个强大的自动化工具，将网页内容通过AI解析转换为Obsidian双链知识图谱。

## ✨ 功能特性

- 🕷️ **智能网页抓取** - 自动提取网页主要内容
- 🤖 **AI内容分析** - 支持OpenAI API或规则引擎分析
- 🔗 **双链图谱生成** - 自动创建知识点之间的双向链接
- 📝 **Obsidian格式** - 生成标准Obsidian markdown格式
- 🏷️ **智能标签** - 自动提取关键词并生成标签
- 📁 **分类管理** - 自动对内容进行分类整理

## 🛠️ 安装依赖

```bash
pip install requests beautifulsoup4
# 可选：如果需要使用OpenAI API
pip install openai
```

## 🚀 快速开始

### 基础用法

```python
from obsidian_knowledge_graph import ObsidianKnowledgeGraphPipeline

# 初始化（使用规则引擎）
pipeline = ObsidianKnowledgeGraphPipeline(doc_dir="doc")

# 处理单个URL
result = pipeline.process_url("https://example.com/article")
print(f"生成文件: {result}")
```

### 命令行使用

```bash
# 处理单个URL
python obsidian_cli.py https://example.com/article

# 批量处理
python obsidian_cli.py https://site1.com https://site2.com --verbose

# 使用配置文件
python obsidian_cli.py https://example.com --config config.json
```

### 运行演示

```bash
# 运行基础演示
python demo.py

# 运行使用示例
python examples.py
```

## 📁 项目结构

```
obsidian-knowledge-graph/
├── obsidian_knowledge_graph.py  # 核心模块
├── obsidian_cli.py             # 命令行工具
├── demo.py                     # 演示脚本
├── examples.py                 # 使用示例
├── config.json                 # 配置文件模板
├── README.md                   # 项目文档
├── doc/                        # 输出目录
└── .gitignore                  # Git忽略文件
```

## ⚙️ 配置说明

### 基础配置

- `api_key`: OpenAI API密钥（可选）
- `doc_dir`: 输出目录（默认为"doc"）
- `batch_size`: 批处理大小
- `delay`: 请求间隔

### 高级配置

编辑 `config.json` 文件进行自定义配置：

```json
{
  "api_key": "your-openai-api-key",
  "doc_dir": "doc",
  "categories": {
    "技术": ["技术", "编程", "代码"],
    "商业": ["商业", "管理", "营销"]
  }
}
```

## 📝 输出格式

生成的Obsidian笔记包含：

```markdown
---
title: 文章标题
category: 技术
source: https://example.com
created: 2025-09-16T10:30:00
tags: [#Python, #AI, #自动化]
---

# 文章标题

## 摘要
文章内容摘要...

## 相关概念
[[Python]] [[人工智能]] [[自动化工具]]

## 关键词
`Python`, `AI`, `自动化`

## 来源
- URL: [https://example.com](https://example.com)
- 创建时间: 2025-09-16T10:30:00

---
*本文档由AI自动生成*
```

## 🎯 使用场景

- 📚 **知识管理** - 将网页文章转换为结构化知识图谱
- 🔍 **信息整理** - 自动提取关键信息和概念关联
- 📖 **学习笔记** - 快速建立学习资料的双链网络
- 🗂️ **内容归档** - 系统化保存和组织网络资源

## 🔧 高级特性

### 双链生成策略
- 关键词自动双链
- 主题概念关联
- 相关内容链接

### 智能分类
- 技术类内容
- 商业管理类
- 研究分析类
- 通用内容

### 内容优化
- 自动摘要生成
- 关键词提取
- 重要性评分

## ⚠️ 注意事项

1. 确保网络连接正常
2. 遵守网站robots.txt规则
3. 合理使用API配额
4. 定期清理生成的文件

## 🤝 贡献指南

欢迎提交Issue和Pull Request！

1. Fork本项目
2. 创建功能分支
3. 提交更改
4. 推送到分支
5. 创建Pull Request

## 📄 许可证

MIT License

## 🙏 致谢

感谢以下开源项目：
- [BeautifulSoup](https://www.crummy.com/software/BeautifulSoup/)
- [Requests](https://docs.python-requests.org/)
- [OpenAI](https://openai.com/)

---

⭐ 如果这个项目对你有帮助，请给个Star！