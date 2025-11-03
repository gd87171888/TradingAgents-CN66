"""
Ollama本地大模型简单示例
演示如何使用Ollama进行股票分析
"""

import os
import sys
from datetime import datetime, timedelta

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from tradingagents.graph import TradingAgentsGraph


def demo_ollama_analysis():
    """使用Ollama进行简单的股票分析"""
    
    print("🦙 Ollama本地大模型股票分析示例")
    print("=" * 60)
    
    # 配置Ollama
    config = {
        "llm_provider": "ollama",
        "deep_think_llm": "deepseek-r1:7b",  # 深度分析模型
        "quick_think_llm": "deepseek-r1:7b",  # 快速分析模型
        "backend_url": "http://localhost:11434/v1",  # 本地Ollama服务器
        "memory_enabled": False,  # 禁用记忆以简化示例
        "online_tools": False,    # 使用离线数据
        "online_news": True,      # 获取在线新闻
    }
    
    print("\n📋 配置信息:")
    print(f"   提供商: {config['llm_provider']}")
    print(f"   深度模型: {config['deep_think_llm']}")
    print(f"   快速模型: {config['quick_think_llm']}")
    print(f"   服务器: {config['backend_url']}")
    print(f"   完全免费，数据隐私安全！")
    
    # 创建交易图
    print("\n🔧 初始化交易分析系统...")
    try:
        graph = TradingAgentsGraph(
            selected_analysts=["market", "fundamentals"],  # 只使用基础分析师
            config=config,
            debug=True
        )
        print("✅ 系统初始化成功")
    except Exception as e:
        print(f"❌ 系统初始化失败: {e}")
        print("\n💡 请检查:")
        print("   1. Ollama是否已安装: ollama --version")
        print("   2. Ollama服务是否运行: ollama list")
        print("   3. 模型是否已下载: ollama pull deepseek-r1:7b")
        return
    
    # 分析股票
    ticker = "AAPL"  # 苹果公司
    curr_date = datetime.now().strftime("%Y-%m-%d")
    
    print(f"\n📊 开始分析股票: {ticker}")
    print(f"   分析日期: {curr_date}")
    print(f"   分析师: 市场分析师、基本面分析师")
    print(f"   使用模型: {config['deep_think_llm']}")
    print("\n⏳ 分析中，请稍候...")
    
    try:
        # 运行分析
        result = graph.run_analysis(
            ticker=ticker,
            curr_date=curr_date
        )
        
        print("\n" + "=" * 60)
        print("✅ 分析完成！")
        print("=" * 60)
        
        # 显示结果
        if result and "final_decision" in result:
            print("\n📈 交易建议:")
            print(result["final_decision"])
        
        if result and "trader_reasoning" in result:
            print("\n💭 交易员推理:")
            print(result["trader_reasoning"])
        
        print("\n" + "=" * 60)
        print("🎉 Ollama本地模型分析完成！")
        print("💰 成本: ¥0.00 (完全免费)")
        print("🔒 数据隐私: 完全安全，所有处理在本地完成")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n❌ 分析失败: {e}")
        print("\n💡 故障排除:")
        print("   1. 检查Ollama服务: ollama list")
        print("   2. 测试模型: ollama run deepseek-r1:7b")
        print("   3. 查看日志获取详细错误信息")


def demo_chinese_stock():
    """使用Ollama分析中国A股"""
    
    print("\n" + "=" * 60)
    print("🇨🇳 使用Ollama分析中国A股")
    print("=" * 60)
    
    # 配置Ollama - 使用Qwen模型（中文优化）
    config = {
        "llm_provider": "ollama",
        "deep_think_llm": "qwen2.5:7b",    # 使用Qwen中文模型
        "quick_think_llm": "qwen2.5:7b",
        "backend_url": "http://localhost:11434/v1",
        "memory_enabled": False,
        "online_tools": False,
        "online_news": True,
    }
    
    print("\n📋 配置信息:")
    print(f"   使用模型: {config['deep_think_llm']} (中文优化)")
    print(f"   完全免费，支持离线分析")
    
    # 创建交易图
    print("\n🔧 初始化系统...")
    try:
        graph = TradingAgentsGraph(
            selected_analysts=["market", "fundamentals"],
            config=config
        )
        print("✅ 系统初始化成功")
    except Exception as e:
        print(f"❌ 初始化失败: {e}")
        print("💡 请先下载Qwen模型: ollama pull qwen2.5:7b")
        return
    
    # 分析A股
    ticker = "600519"  # 贵州茅台
    curr_date = datetime.now().strftime("%Y-%m-%d")
    
    print(f"\n📊 分析A股: {ticker} (贵州茅台)")
    print(f"   日期: {curr_date}")
    print("\n⏳ 分析中...")
    
    try:
        result = graph.run_analysis(ticker=ticker, curr_date=curr_date)
        
        print("\n✅ 分析完成！")
        if result and "final_decision" in result:
            print("\n📈 交易建议:")
            print(result["final_decision"])
        
        print("\n🎉 中文股票分析完成！")
        
    except Exception as e:
        print(f"\n❌ 分析失败: {e}")


def demo_remote_ollama():
    """使用远程Ollama服务器"""
    
    print("\n" + "=" * 60)
    print("🌐 使用远程Ollama服务器")
    print("=" * 60)
    
    # 配置远程Ollama
    remote_url = "http://49.72.92.72:11434/v1"
    
    config = {
        "llm_provider": "ollama",
        "deep_think_llm": "deepseek-r1:7b",
        "quick_think_llm": "deepseek-r1:7b",
        "backend_url": remote_url,  # 远程服务器地址
        "memory_enabled": False,
    }
    
    print(f"\n📋 配置信息:")
    print(f"   远程服务器: {remote_url}")
    print(f"   模型: {config['deep_think_llm']}")
    
    print("\n🔧 初始化系统...")
    try:
        graph = TradingAgentsGraph(
            selected_analysts=["market"],
            config=config
        )
        print("✅ 连接远程服务器成功")
        
        # 简单测试
        print("\n📊 运行测试分析...")
        result = graph.run_analysis(
            ticker="TSLA",
            curr_date=datetime.now().strftime("%Y-%m-%d")
        )
        print("✅ 远程分析成功！")
        
    except Exception as e:
        print(f"❌ 连接失败: {e}")
        print("\n💡 请检查:")
        print("   1. 远程服务器是否可访问")
        print("   2. 防火墙是否允许11434端口")
        print("   3. 网络连接是否正常")


def main():
    """主函数"""
    
    print("\n" + "=" * 60)
    print("🦙 Ollama本地大模型集成示例")
    print("=" * 60)
    print("\nOllama优势:")
    print("  ✅ 完全免费 - 无需API密钥，无调用限制")
    print("  ✅ 数据隐私 - 所有处理在本地完成")
    print("  ✅ 离线运行 - 无需互联网连接")
    print("  ✅ 多模型支持 - DeepSeek、Qwen、Llama等")
    print("  ✅ 简单易用 - 一键安装，命令行管理")
    
    print("\n选择示例:")
    print("1. 基础示例 - 使用Ollama分析美股")
    print("2. 中文股票 - 使用Qwen分析A股")
    print("3. 远程服务器 - 连接远程Ollama服务")
    print("4. 运行全部示例")
    print("0. 退出")
    
    choice = input("\n请选择 (0-4): ").strip()
    
    if choice == "1":
        demo_ollama_analysis()
    elif choice == "2":
        demo_chinese_stock()
    elif choice == "3":
        demo_remote_ollama()
    elif choice == "4":
        demo_ollama_analysis()
        demo_chinese_stock()
        demo_remote_ollama()
    elif choice == "0":
        print("👋 再见！")
    else:
        print("❌ 无效选择")
    
    print("\n" + "=" * 60)
    print("📚 更多信息:")
    print("   - Ollama官网: https://ollama.com/")
    print("   - 模型库: https://ollama.com/library")
    print("   - 文档: docs/ollama_integration_guide.md")
    print("=" * 60)


if __name__ == "__main__":
    main()
