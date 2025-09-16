#!/usr/bin/env python3
"""
Obsidian知识图谱自动化生成器
将网页内容通过AI解析后自动创建双链知识图谱，保存到doc目录
"""

import requests
import json
import re
import os
import datetime
from typing import Dict, List, Set, Tuple
from urllib.parse import urlparse, urljoin
from bs4 import BeautifulSoup
try:
    import openai
except ImportError:
    openai = None
from dataclasses import dataclass

@dataclass
class KnowledgeNode:
    """知识节点数据结构"""
    title: str
    content: str
    keywords: List[str]
    links: List[str]
    category: str
    source_url: str
    created_at: str

class WebContentExtractor:
    """网页内容提取器"""

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })

    def extract_content(self, url: str) -> Dict[str, str]:
        """从URL提取网页内容"""
        try:
            response = self.session.get(url, timeout=30)
            response.raise_for_status()

            soup = BeautifulSoup(response.content, 'html.parser')

            # 移除脚本和样式
            for script in soup(["script", "style"]):
                script.decompose()

            # 提取标题
            title = soup.find('title')
            title = title.get_text().strip() if title else "无标题"

            # 提取主要内容
            content_selectors = [
                'article', 'main', '.content', '.post-content',
                '.entry-content', '.article-body', '#content'
            ]

            content = ""
            for selector in content_selectors:
                elements = soup.select(selector)
                if elements:
                    content = elements[0].get_text().strip()
                    break

            if not content:
                content = soup.get_text().strip()

            # 清理内容
            content = re.sub(r'\s+', ' ', content)
            content = content[:10000]  # 限制长度

            return {
                'title': title,
                'content': content,
                'url': url,
                'extracted_at': datetime.datetime.now().isoformat()
            }

        except Exception as e:
            print(f"提取网页内容失败: {e}")
            return None

class AIAnalyzer:
    """AI内容分析器"""

    def __init__(self, api_key: str = None):
        # 如果有API key且openai可用则使用，否则使用模拟分析
        self.api_key = api_key and openai is not None
        if self.api_key:
            openai.api_key = api_key

    def analyze_content(self, content_data: Dict[str, str]) -> Dict[str, any]:
        """使用AI分析网页内容，提取关键信息"""

        if self.api_key:
            return self._analyze_with_openai(content_data)
        else:
            return self._analyze_with_rules(content_data)

    def _analyze_with_openai(self, content_data: Dict[str, str]) -> Dict[str, any]:
        """使用OpenAI API进行分析"""
        if openai is None:
            print("OpenAI模块未安装，使用规则引擎分析")
            return self._analyze_with_rules(content_data)

        try:
            prompt = f"""
            分析以下网页内容，提取关键信息：

            标题: {content_data['title']}
            内容: {content_data['content'][:3000]}

            请以JSON格式返回：
            {{
                "summary": "内容摘要(100字以内)",
                "keywords": ["关键词1", "关键词2", "关键词3"],
                "main_topics": ["主题1", "主题2"],
                "related_concepts": ["相关概念1", "相关概念2"],
                "category": "内容分类",
                "importance_score": 1-10的重要性评分
            }}
            """

            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=500,
                temperature=0.3
            )

            result = json.loads(response.choices[0].message.content)
            return result

        except Exception as e:
            print(f"OpenAI分析失败: {e}")
            return self._analyze_with_rules(content_data)

    def _analyze_with_rules(self, content_data: Dict[str, str]) -> Dict[str, any]:
        """使用规则引擎进行基础分析"""
        title = content_data['title']
        content = content_data['content']

        # 提取关键词
        keywords = self._extract_keywords(content)

        # 确定分类
        category = self._categorize_content(title, content)

        # 生成摘要
        summary = self._generate_summary(content)

        # 提取主题
        main_topics = self._extract_topics(title, content)

        return {
            'summary': summary,
            'keywords': keywords[:10],
            'main_topics': main_topics[:5],
            'related_concepts': keywords[5:15],
            'category': category,
            'importance_score': 5
        }

    def _extract_keywords(self, content: str) -> List[str]:
        """提取关键词"""
        # 简单的关键词提取
        words = re.findall(r'\b[\u4e00-\u9fa5a-zA-Z]{2,}\b', content)
        word_freq = {}

        for word in words:
            if len(word) > 1:
                word_freq[word] = word_freq.get(word, 0) + 1

        # 按频率排序
        sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
        return [word for word, freq in sorted_words[:20]]

    def _categorize_content(self, title: str, content: str) -> str:
        """内容分类"""
        tech_keywords = ['技术', '编程', '代码', '开发', 'API', '算法', '数据库']
        business_keywords = ['商业', '管理', '营销', '策略', '市场']
        research_keywords = ['研究', '论文', '分析', '报告', '调研']

        text = (title + content).lower()

        if any(keyword in text for keyword in tech_keywords):
            return '技术'
        elif any(keyword in text for keyword in business_keywords):
            return '商业'
        elif any(keyword in text for keyword in research_keywords):
            return '研究'
        else:
            return '通用'

    def _generate_summary(self, content: str) -> str:
        """生成摘要"""
        sentences = re.split(r'[。！？]', content)
        if len(sentences) > 3:
            return '。'.join(sentences[:3]) + '。'
        return content[:200] + '...'

    def _extract_topics(self, title: str, content: str) -> List[str]:
        """提取主题"""
        topics = []

        # 从标题提取
        if title:
            topics.append(title)

        # 从内容中提取可能的主题
        topic_patterns = [
            r'关于(.{2,10})',
            r'(.{2,10})的解决方案',
            r'如何(.{2,10})',
            r'(.{2,10})指南'
        ]

        for pattern in topic_patterns:
            matches = re.findall(pattern, content)
            topics.extend(matches[:3])

        return list(set(topics))[:5]

class KnowledgeGraphGenerator:
    """知识图谱生成器"""

    def __init__(self, doc_dir: str = "doc"):
        self.doc_dir = doc_dir
        self.ensure_doc_dir()

    def ensure_doc_dir(self):
        """确保doc目录存在"""
        if not os.path.exists(self.doc_dir):
            os.makedirs(self.doc_dir)

    def generate_knowledge_node(self, content_data: Dict, analysis_result: Dict) -> KnowledgeNode:
        """生成知识节点"""
        node = KnowledgeNode(
            title=content_data['title'],
            content=analysis_result['summary'],
            keywords=analysis_result['keywords'],
            links=self._generate_double_links(analysis_result),
            category=analysis_result['category'],
            source_url=content_data['url'],
            created_at=datetime.datetime.now().isoformat()
        )
        return node

    def _generate_double_links(self, analysis_result: Dict) -> List[str]:
        """生成双链"""
        links = []

        # 为关键词创建双链
        for keyword in analysis_result['keywords'][:5]:
            links.append(f"[[{keyword}]]")

        # 为主题创建双链
        for topic in analysis_result['main_topics']:
            links.append(f"[[{topic}]]")

        # 为相关概念创建双链
        for concept in analysis_result['related_concepts'][:3]:
            links.append(f"[[{concept}]]")

        return list(set(links))

    def create_obsidian_note(self, node: KnowledgeNode) -> str:
        """创建Obsidian格式的笔记"""
        # 生成安全的文件名
        safe_title = re.sub(r'[^\w\u4e00-\u9fa5\s-]', '', node.title)
        safe_title = re.sub(r'\s+', '-', safe_title)
        filename = f"{safe_title}-{datetime.datetime.now().strftime('%Y%m%d-%H%M%S')}.md"

        # 创建markdown内容
        content = f"""---
title: {node.title}
category: {node.category}
source: {node.source_url}
created: {node.created_at}
tags: [{', '.join([f'#{keyword}' for keyword in node.keywords[:5]])}]
---

# {node.title}

## 摘要
{node.content}

## 相关概念
{' '.join(node.links)}

## 关键词
{', '.join([f'`{keyword}`' for keyword in node.keywords])}

## 来源
- URL: [{node.source_url}]({node.source_url})
- 创建时间: {node.created_at}

## 标签
{' '.join([f'#{keyword}' for keyword in node.keywords[:10]])}

---
*本文档由AI自动生成，来源于网页内容分析*
"""

        # 保存文件
        filepath = os.path.join(self.doc_dir, filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)

        return filepath

class ObsidianKnowledgeGraphPipeline:
    """完整的知识图谱生成流水线"""

    def __init__(self, api_key: str = None, doc_dir: str = "doc"):
        self.extractor = WebContentExtractor()
        self.analyzer = AIAnalyzer(api_key)
        self.generator = KnowledgeGraphGenerator(doc_dir)

    def process_url(self, url: str) -> str:
        """处理单个URL，生成知识图谱"""
        print(f"正在处理URL: {url}")

        # 1. 提取网页内容
        content_data = self.extractor.extract_content(url)
        if not content_data:
            return None

        print(f"✓ 内容提取完成: {content_data['title']}")

        # 2. AI分析
        analysis_result = self.analyzer.analyze_content(content_data)
        print(f"✓ AI分析完成，分类: {analysis_result['category']}")

        # 3. 生成知识节点
        node = self.generator.generate_knowledge_node(content_data, analysis_result)

        # 4. 创建Obsidian笔记
        filepath = self.generator.create_obsidian_note(node)
        print(f"✓ Obsidian笔记已保存: {filepath}")

        return filepath

    def process_urls(self, urls: List[str]) -> List[str]:
        """批量处理多个URL"""
        results = []
        for url in urls:
            try:
                result = self.process_url(url)
                if result:
                    results.append(result)
            except Exception as e:
                print(f"处理URL失败 {url}: {e}")

        return results

def main():
    """主函数，演示用法"""
    # 初始化流水线（如果有OpenAI API key，可以传入）
    pipeline = ObsidianKnowledgeGraphPipeline(
        api_key=None,  # 设置为你的OpenAI API key，或保持None使用规则引擎
        doc_dir="doc"
    )

    # 示例URL列表
    test_urls = [
        "https://example.com/article1",
        "https://example.com/article2"
    ]

    print("Obsidian知识图谱自动化生成器启动...")
    print("=" * 50)

    # 处理URL列表
    results = pipeline.process_urls(test_urls)

    print("=" * 50)
    print(f"处理完成！共生成 {len(results)} 个知识图谱文件")
    for result in results:
        print(f"- {result}")

if __name__ == "__main__":
    main()