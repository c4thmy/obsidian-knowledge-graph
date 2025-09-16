#!/usr/bin/env python3
"""
使用示例脚本：展示如何在实际项目中使用Obsidian知识图谱生成器
"""

from obsidian_knowledge_graph import ObsidianKnowledgeGraphPipeline

def example_basic_web_analysis():
    """基础网页分析示例"""
    print("=== 基础网页分析示例 ===")

    # 初始化流水线
    pipeline = ObsidianKnowledgeGraphPipeline(doc_dir="doc")

    # 示例URL（实际使用时替换为真实URL）
    example_urls = [
        "https://docs.python.org/3/tutorial/",
        "https://github.com/features",
        "https://obsidian.md/features"
    ]

    print("如果要分析真实网页，请取消注释以下代码:")
    print("# for url in example_urls:")
    print("#     result = pipeline.process_url(url)")
    print("#     print(f'生成笔记: {result}')")

def example_custom_content():
    """自定义内容分析示例"""
    print("\n=== 自定义内容分析示例 ===")

    pipeline = ObsidianKnowledgeGraphPipeline(doc_dir="doc")

    # 自定义内容数据
    custom_content = {
        'title': 'Vue.js响应式原理深度解析',
        'content': '''
        Vue.js是一款渐进式JavaScript框架，其核心特性是响应式数据绑定。
        响应式原理基于Object.defineProperty()和Proxy实现数据劫持。
        当数据发生变化时，视图会自动更新，这是通过依赖收集和派发更新实现的。
        Vue 3使用Proxy替代了Vue 2的Object.defineProperty，提供了更好的性能和功能。
        响应式系统包括：Reactive、Ref、Computed、Watch等API。
        ''',
        'url': 'https://example.com/vue-reactivity',
        'extracted_at': '2025-09-16T13:00:00'
    }

    # 分析内容
    analysis = pipeline.analyzer.analyze_content(custom_content)
    print(f"分析结果 - 分类: {analysis['category']}")
    print(f"关键词: {', '.join(analysis['keywords'][:5])}")

    # 生成知识节点
    node = pipeline.generator.generate_knowledge_node(custom_content, analysis)

    # 保存笔记
    filepath = pipeline.generator.create_obsidian_note(node)
    print(f"笔记已保存: {filepath}")

def example_batch_analysis():
    """批量分析示例"""
    print("\n=== 批量分析示例 ===")

    pipeline = ObsidianKnowledgeGraphPipeline(doc_dir="doc")

    # 批量内容数据
    batch_contents = [
        {
            'title': 'Docker容器化部署最佳实践',
            'content': '''
            Docker是一个开源的容器化平台，可以将应用程序及其依赖打包成轻量级容器。
            容器化的优势包括：环境一致性、快速部署、资源隔离、扩展性强。
            最佳实践：使用多阶段构建、优化镜像大小、合理设置健康检查。
            配合Kubernetes使用可以实现容器编排和自动化管理。
            ''',
            'url': 'https://example.com/docker-practices',
            'extracted_at': '2025-09-16T13:10:00'
        },
        {
            'title': '微服务架构设计原则',
            'content': '''
            微服务架构将单体应用拆分为多个独立的服务，每个服务负责特定的业务功能。
            设计原则：单一职责、独立部署、去中心化、容错性、可监控性。
            服务间通信可以使用HTTP API、消息队列、gRPC等方式。
            需要考虑服务发现、配置管理、链路追踪、熔断降级等问题。
            ''',
            'url': 'https://example.com/microservices-design',
            'extracted_at': '2025-09-16T13:20:00'
        }
    ]

    results = []
    for i, content in enumerate(batch_contents, 1):
        print(f"\n[{i}/{len(batch_contents)}] 处理: {content['title']}")

        # 分析
        analysis = pipeline.analyzer.analyze_content(content)

        # 生成节点
        node = pipeline.generator.generate_knowledge_node(content, analysis)

        # 保存
        filepath = pipeline.generator.create_obsidian_note(node)
        print(f"  保存完成: {filepath}")
        results.append(filepath)

    print(f"\n批量处理完成，共生成 {len(results)} 个笔记")

def example_cli_usage():
    """命令行使用示例"""
    print("\n=== 命令行使用示例 ===")

    print("使用命令行工具的示例:")
    print("1. 基础用法:")
    print("   python obsidian_cli.py https://example.com/article")
    print()
    print("2. 批量处理:")
    print("   python obsidian_cli.py https://site1.com https://site2.com --verbose")
    print()
    print("3. 使用配置文件:")
    print("   python obsidian_cli.py https://example.com --config config.json")
    print()
    print("4. 指定输出目录:")
    print("   python obsidian_cli.py https://example.com --doc-dir my_notes")

def main():
    """主函数"""
    print("Obsidian知识图谱生成器 - 使用示例")
    print("=" * 50)

    # 运行各种示例
    example_basic_web_analysis()
    example_custom_content()
    example_batch_analysis()
    example_cli_usage()

    print("\n" + "=" * 50)
    print("所有示例运行完成！")
    print("生成的笔记保存在doc目录中，可以导入到Obsidian中使用。")

if __name__ == "__main__":
    main()