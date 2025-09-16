#!/usr/bin/env python3
"""
演示脚本：展示如何使用Obsidian知识图谱生成器
"""

from obsidian_knowledge_graph import ObsidianKnowledgeGraphPipeline
import time

def demo_basic_usage():
    """基础用法演示"""
    print("=" * 60)
    print("基础用法演示")
    print("=" * 60)

    # 初始化（使用规则引擎）
    pipeline = ObsidianKnowledgeGraphPipeline(doc_dir="doc")

    # 模拟网页内容（因为我们无法访问真实网页）
    demo_content = {
        'title': 'Python自动化脚本开发指南',
        'content': '''
        Python是一种功能强大的编程语言，广泛应用于自动化脚本开发。
        本文将介绍如何使用Python开发自动化工具，包括文件处理、网络爬虫、数据分析等方面。
        自动化脚本可以大大提高工作效率，减少重复性劳动。
        主要技术栈包括：requests库用于网络请求，pandas用于数据处理，selenium用于浏览器自动化。
        在实际开发中，需要考虑异常处理、日志记录、配置管理等关键问题。
        ''',
        'url': 'https://example.com/python-automation-guide',
        'extracted_at': '2025-09-16T10:30:00'
    }

    # 使用分析器直接分析内容
    analysis_result = pipeline.analyzer.analyze_content(demo_content)
    print(f"[OK] AI分析完成，分类: {analysis_result['category']}")
    print(f"[OK] 关键词: {', '.join(analysis_result['keywords'][:5])}")

    # 生成知识节点
    node = pipeline.generator.generate_knowledge_node(demo_content, analysis_result)

    # 创建Obsidian笔记
    filepath = pipeline.generator.create_obsidian_note(node)
    print(f"[OK] Obsidian笔记已保存: {filepath}")

    return filepath

def demo_batch_processing():
    """批量处理演示"""
    print("\n" + "=" * 60)
    print("批量处理演示")
    print("=" * 60)

    pipeline = ObsidianKnowledgeGraphPipeline(doc_dir="doc")

    # 模拟多个内容
    demo_contents = [
        {
            'title': '机器学习算法概述',
            'content': '''
            机器学习是人工智能的一个重要分支，包括监督学习、无监督学习和强化学习。
            常见算法有线性回归、决策树、神经网络、支持向量机等。
            数据预处理是机器学习的关键步骤，包括数据清洗、特征选择、特征工程。
            ''',
            'url': 'https://example.com/ml-overview',
            'extracted_at': '2025-09-16T11:00:00'
        },
        {
            'title': 'Obsidian使用技巧',
            'content': '''
            Obsidian是一款强大的知识管理工具，支持双链笔记和图谱可视化。
            主要特性包括：Markdown编辑、插件系统、主题定制、双向链接。
            使用技巧：建立MOC地图、使用标签系统、创建模板、利用快捷键。
            ''',
            'url': 'https://example.com/obsidian-tips',
            'extracted_at': '2025-09-16T11:30:00'
        }
    ]

    results = []
    for i, content in enumerate(demo_contents, 1):
        print(f"\n[{i}/{len(demo_contents)}] 处理: {content['title']}")

        # 分析内容
        analysis_result = pipeline.analyzer.analyze_content(content)
        print(f"  [OK] 分类: {analysis_result['category']}")

        # 生成知识节点
        node = pipeline.generator.generate_knowledge_node(content, analysis_result)

        # 创建笔记
        filepath = pipeline.generator.create_obsidian_note(node)
        print(f"  [OK] 笔记保存: {filepath}")
        results.append(filepath)

        time.sleep(0.5)  # 短暂延迟

    return results

def demo_advanced_features():
    """高级特性演示"""
    print("\n" + "=" * 60)
    print("高级特性演示")
    print("=" * 60)

    pipeline = ObsidianKnowledgeGraphPipeline(doc_dir="doc")

    # 演示自定义分析
    content = {
        'title': '区块链技术与智能合约',
        'content': '''
        区块链是一种去中心化的分布式账本技术，具有不可篡改、透明公开的特点。
        智能合约是运行在区块链上的自动执行合约，可以实现无需第三方的交易。
        主要应用场景包括：数字货币、供应链管理、身份认证、投票系统。
        技术挑战：可扩展性、能耗问题、监管合规、用户体验。
        未来发展趋势：DeFi金融、NFT数字藏品、元宇宙、Web3。
        ''',
        'url': 'https://example.com/blockchain-guide',
        'extracted_at': '2025-09-16T12:00:00'
    }

    # 分析
    analysis = pipeline.analyzer.analyze_content(content)

    # 生成节点
    node = pipeline.generator.generate_knowledge_node(content, analysis)

    print(f"标题: {node.title}")
    print(f"分类: {node.category}")
    print(f"关键词: {', '.join(node.keywords[:8])}")
    print(f"双链: {', '.join(node.links[:5])}")

    # 保存
    filepath = pipeline.generator.create_obsidian_note(node)
    print(f"[OK] 高级特性笔记保存: {filepath}")

    return filepath

def show_results_summary():
    """显示结果汇总"""
    print("\n" + "=" * 60)
    print("生成结果汇总")
    print("=" * 60)

    import os
    doc_files = [f for f in os.listdir("doc") if f.endswith('.md')]

    print(f"doc目录中共有 {len(doc_files)} 个markdown文件:")
    for i, filename in enumerate(doc_files[-5:], 1):  # 显示最新的5个
        print(f"  {i}. {filename}")

    if doc_files:
        # 读取最新生成的文件内容示例
        latest_file = doc_files[-1]
        filepath = os.path.join("doc", latest_file)

        print(f"\n最新生成文件预览 ({latest_file}):")
        print("-" * 40)
        with open(filepath, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            for line in lines[:15]:  # 显示前15行
                print(line.rstrip())
        print("-" * 40)

def main():
    """主演示函数"""
    print("Obsidian知识图谱生成器演示")
    print("自动将网页内容转换为双链知识图谱")

    try:
        # 1. 基础用法
        demo_basic_usage()

        # 2. 批量处理
        demo_batch_processing()

        # 3. 高级特性
        demo_advanced_features()

        # 4. 结果汇总
        show_results_summary()

        print("\n" + "=" * 20)
        print("演示完成！请查看doc目录中生成的Obsidian笔记。")
        print("你可以将这些.md文件复制到你的Obsidian笔记库中使用。")

    except Exception as e:
        print(f"\n演示过程中出错: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()