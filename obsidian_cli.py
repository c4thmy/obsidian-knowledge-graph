#!/usr/bin/env python3
"""
Obsidian知识图谱CLI工具
命令行界面，方便快速使用
"""

import argparse
import json
import sys
from obsidian_knowledge_graph import ObsidianKnowledgeGraphPipeline

def main():
    parser = argparse.ArgumentParser(description='Obsidian知识图谱自动生成器')

    # 基础参数
    parser.add_argument('urls', nargs='+', help='要处理的URL列表')
    parser.add_argument('--api-key', help='OpenAI API密钥')
    parser.add_argument('--doc-dir', default='doc', help='输出目录（默认: doc）')
    parser.add_argument('--config', help='配置文件路径（JSON格式）')

    # 高级选项
    parser.add_argument('--batch-size', type=int, default=5, help='批处理大小（默认: 5）')
    parser.add_argument('--delay', type=int, default=1, help='请求间隔秒数（默认: 1）')
    parser.add_argument('--verbose', '-v', action='store_true', help='详细输出')

    args = parser.parse_args()

    # 读取配置文件
    config = {}
    if args.config:
        try:
            with open(args.config, 'r', encoding='utf-8') as f:
                config = json.load(f)
        except Exception as e:
            print(f"配置文件读取失败: {e}")
            sys.exit(1)

    # 合并参数
    api_key = args.api_key or config.get('api_key')
    doc_dir = args.doc_dir or config.get('doc_dir', 'doc')

    # 初始化流水线
    pipeline = ObsidianKnowledgeGraphPipeline(api_key=api_key, doc_dir=doc_dir)

    print("Obsidian知识图谱生成器")
    print("=" * 50)
    print(f"输出目录: {doc_dir}")
    print(f"API模式: {'OpenAI' if api_key else '规则引擎'}")
    print(f"处理URL数量: {len(args.urls)}")
    print("=" * 50)

    # 处理URL
    success_count = 0
    for i, url in enumerate(args.urls, 1):
        try:
            if args.verbose:
                print(f"\n[{i}/{len(args.urls)}] 处理: {url}")
            else:
                print(f"[{i}/{len(args.urls)}] 处理中...")

            result = pipeline.process_url(url)
            if result:
                success_count += 1
                if args.verbose:
                    print(f"✓ 成功生成: {result}")
            else:
                print(f"✗ 处理失败: {url}")

            # 添加延迟
            if i < len(args.urls):
                import time
                time.sleep(args.delay)

        except KeyboardInterrupt:
            print("\n\n用户中断操作")
            break
        except Exception as e:
            print(f"✗ 处理出错 {url}: {e}")

    print("\n" + "=" * 50)
    print(f"处理完成！成功: {success_count}/{len(args.urls)}")

if __name__ == "__main__":
    main()