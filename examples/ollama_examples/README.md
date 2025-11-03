# Ollama 本地大模型示例

这个目录包含使用Ollama本地大模型进行股票分析的示例代码。

## 🦙 什么是 Ollama？

Ollama 是一个开源的本地大模型运行平台，可以让你在自己的电脑上运行各种开源大模型。

### 主要优势

- **完全免费**: 无需API密钥，无调用次数限制
- **数据隐私**: 所有数据在本地处理，不上传云端
- **离线运行**: 无需互联网连接
- **多模型支持**: DeepSeek-R1、Qwen、Llama等

## 📥 快速开始

### 1. 安装 Ollama

访问 [Ollama官网](https://ollama.com/) 下载并安装。

### 2. 下载模型

```bash
# 推荐：DeepSeek-R1 7B（平衡性能）
ollama pull deepseek-r1:7b

# 或者：Qwen 7B（中文优化）
ollama pull qwen2.5:7b

# 或者：Llama 3.1 8B（通用能力）
ollama pull llama3.1:8b
```

### 3. 配置环境

编辑 `.env` 文件：

```bash
OLLAMA_BASE_URL=http://localhost:11434/v1
OLLAMA_API_KEY=ollama
```

### 4. 运行示例

```bash
# 运行简单示例
python examples/ollama_examples/demo_ollama_simple.py
```

## 📚 示例文件

### demo_ollama_simple.py

基础示例，演示：
- 使用Ollama分析美股
- 使用Qwen分析中国A股
- 连接远程Ollama服务器

## 🎯 支持的模型

### DeepSeek-R1 系列（推理专家）
```bash
ollama pull deepseek-r1:7b    # 推荐：平衡性能
ollama pull deepseek-r1:8b
ollama pull deepseek-r1:14b
ollama pull deepseek-r1:32b   # 高性能
```

### Qwen 系列（中文专家）
```bash
ollama pull qwen2.5:7b        # 推荐：中文优化
ollama pull qwen2.5:14b
ollama pull qwen2.5:32b       # 高性能中文
```

### Llama 系列（通用专家）
```bash
ollama pull llama3.1:8b       # Meta最新
ollama pull llama3.1:70b      # 高性能
```

### 轻量级模型
```bash
ollama pull smollm2:135m      # 超轻量，快速测试
ollama pull deepseek-r1:1.5b  # 轻量级推理
```

## ⚙️ 配置示例

### 本地部署

使用 `config/ollama_config_example.json`:

```json
{
  "llm_provider": "ollama",
  "deep_think_llm": "deepseek-r1:7b",
  "quick_think_llm": "deepseek-r1:7b",
  "backend_url": "http://localhost:11434/v1"
}
```

### 远程服务器

使用 `config/ollama_remote_config_example.json`:

```json
{
  "llm_provider": "ollama",
  "deep_think_llm": "deepseek-r1:32b",
  "quick_think_llm": "deepseek-r1:7b",
  "backend_url": "http://49.72.92.72:11434/v1"
}
```

## 📊 命令行使用

```bash
# 基础分析
python -m cli.main analyze AAPL \
  --provider ollama \
  --model deepseek-r1:7b

# 使用配置文件
python -m cli.main analyze TSLA \
  --config config/ollama_config_example.json

# 分析中国A股
python -m cli.main analyze 600519 \
  --provider ollama \
  --model qwen2.5:7b
```

## 🔧 Python代码使用

```python
from tradingagents.graph import TradingAgentsGraph

# 创建配置
config = {
    "llm_provider": "ollama",
    "deep_think_llm": "deepseek-r1:7b",
    "quick_think_llm": "deepseek-r1:7b",
    "backend_url": "http://localhost:11434/v1",
}

# 初始化
graph = TradingAgentsGraph(config=config)

# 运行分析
result = graph.run_analysis(ticker="AAPL", curr_date="2024-03-15")
```

## 🐛 故障排除

### 连接失败

```bash
# 检查Ollama是否运行
ollama list

# 测试模型
ollama run deepseek-r1:7b
```

### 模型不存在

```bash
# 下载模型
ollama pull deepseek-r1:7b

# 查看已下载的模型
ollama list
```

### 显存不足

使用更小的模型：
```bash
ollama pull deepseek-r1:1.5b  # 只需要2-4GB显存
```

## 📖 详细文档

查看完整文档：`docs/ollama_integration_guide.md`

## 🔗 相关链接

- [Ollama官网](https://ollama.com/)
- [Ollama GitHub](https://github.com/ollama/ollama)
- [模型库](https://ollama.com/library)
- [TradingAgents-CN文档](../../README.md)

## 💡 推荐配置

### 日常使用（8-16GB显存）
- 深度分析：`deepseek-r1:7b`
- 快速任务：`deepseek-r1:7b`
- 中文股票：`qwen2.5:7b`

### 高性能（24GB+显存）
- 深度分析：`deepseek-r1:32b`
- 快速任务：`deepseek-r1:7b`
- 中文股票：`qwen2.5:32b`

### 轻量级（4-8GB显存）
- 深度分析：`deepseek-r1:1.5b`
- 快速任务：`smollm2:135m`

## 🎉 开始使用

```bash
# 1. 安装Ollama
# 2. 下载模型
ollama pull deepseek-r1:7b

# 3. 运行示例
python examples/ollama_examples/demo_ollama_simple.py
```

祝你使用愉快！🚀
