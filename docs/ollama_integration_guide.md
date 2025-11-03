# Ollama 本地大模型集成指南

## 🦙 什么是 Ollama？

Ollama 是一个开源的本地大模型运行平台，让你可以在自己的电脑或服务器上运行各种主流的开源大模型，包括：
- **DeepSeek-R1**: 强大的推理能力，适合复杂分析
- **Qwen (通义千问)**: 阿里巴巴开源，中文能力出众
- **Llama**: Meta开源，综合能力强
- **Gemma**: Google开源，轻量高效
- **Mistral**: 欧洲顶级开源模型

## ✨ 优势

1. **完全免费**: 无需API密钥，无调用次数限制
2. **数据隐私**: 所有数据在本地处理，不会上传到云端
3. **离线运行**: 无需互联网连接，随时随地使用
4. **多模型支持**: 轻松切换不同规模和能力的模型
5. **简单易用**: 一键安装，命令行管理

## 📥 安装 Ollama

### Windows/Mac/Linux

1. 访问 [Ollama官网](https://ollama.com/) 下载安装程序
2. 运行安装程序，按提示完成安装
3. Ollama会自动在后台运行

### 验证安装

```bash
# 检查Ollama版本
ollama --version

# 查看已安装的模型
ollama list
```

## 🚀 下载模型

### 推荐模型（按资源需求排序）

#### 💡 轻量级模型（适合快速测试，2-8GB显存）

```bash
# SmolLM2 - 135M参数，超轻量
ollama pull smollm2:135m

# DeepSeek-R1 1.5B - 推理能力强
ollama pull deepseek-r1:1.5b

# Qwen 2.5 1.5B - 中文优化
ollama pull qwen2.5:1.5b
```

#### ⚡ 平衡性能（推荐日常使用，8-16GB显存）

```bash
# DeepSeek-R1 7B - 推理+分析平衡（推荐）
ollama pull deepseek-r1:7b

# Qwen 2.5 7B - 中文表现优秀
ollama pull qwen2.5:7b

# Llama 3.1 8B - 通用能力强
ollama pull llama3.1:8b
```

#### 🚀 高性能模型（需要强大硬件，24GB+显存）

```bash
# DeepSeek-R1 32B - 旗舰级推理
ollama pull deepseek-r1:32b

# Qwen 2.5 32B - 中文能力卓越
ollama pull qwen2.5:32b

# Llama 3.1 70B - 综合能力强（需要48GB+显存）
ollama pull llama3.1:70b
```

### 查看下载进度

```bash
# 查看模型下载状态
ollama list
```

## ⚙️ 配置 TradingAgents-CN

### 1. 设置环境变量

编辑 `.env` 文件，添加或修改以下配置：

```bash
# Ollama服务器地址
# 本地部署使用默认地址
OLLAMA_BASE_URL=http://localhost:11434/v1

# 如果使用远程Ollama服务器
# OLLAMA_BASE_URL=http://49.72.92.72:11434/v1

# API密钥（Ollama不需要，保持默认即可）
OLLAMA_API_KEY=ollama
```

### 2. 创建分析配置

创建一个使用Ollama的配置文件 `config_ollama.json`:

```json
{
  "llm_provider": "ollama",
  "deep_think_llm": "deepseek-r1:7b",
  "quick_think_llm": "deepseek-r1:7b",
  "backend_url": "http://localhost:11434/v1",
  "memory_enabled": true,
  "online_tools": false,
  "online_news": true
}
```

**配置说明**：
- `llm_provider`: 设置为 "ollama"
- `deep_think_llm`: 深度思考使用的模型（复杂分析）
- `quick_think_llm`: 快速思考使用的模型（简单任务）
- `backend_url`: Ollama服务器地址
- 可以为两个LLM设置不同的模型，例如：
  - `deep_think_llm`: "deepseek-r1:32b" (高性能)
  - `quick_think_llm`: "deepseek-r1:7b" (轻量快速)

### 3. 使用远程Ollama服务器

如果使用提供的远程服务器 `http://49.72.92.72:11434/`:

```json
{
  "llm_provider": "ollama",
  "deep_think_llm": "deepseek-r1:7b",
  "quick_think_llm": "deepseek-r1:7b",
  "backend_url": "http://49.72.92.72:11434/v1",
  "memory_enabled": true
}
```

## 📊 运行分析

### 命令行方式

```bash
# 使用Ollama分析股票
python -m cli.main analyze AAPL \
  --provider ollama \
  --model deepseek-r1:7b \
  --quick-model deepseek-r1:7b

# 分析中国A股
python -m cli.main analyze 000001 \
  --provider ollama \
  --model qwen2.5:7b \
  --quick-model qwen2.5:7b

# 使用配置文件
python -m cli.main analyze TSLA --config config_ollama.json
```

### Python代码方式

```python
from tradingagents.graph import TradingAgentsGraph

# 创建配置
config = {
    "llm_provider": "ollama",
    "deep_think_llm": "deepseek-r1:7b",
    "quick_think_llm": "deepseek-r1:7b",
    "backend_url": "http://localhost:11434/v1",
}

# 初始化交易图
graph = TradingAgentsGraph(
    selected_analysts=["market", "fundamentals", "news"],
    config=config
)

# 运行分析
result = graph.run_analysis(
    ticker="AAPL",
    curr_date="2024-03-15"
)

print(result)
```

### Web界面方式

1. 启动Web应用：
```bash
python start_web.py
```

2. 在浏览器中打开 `http://localhost:8501`

3. 在"LLM配置"部分：
   - 选择 "Ollama" 作为提供商
   - 输入模型名称（如：`deepseek-r1:7b`）
   - 设置服务器地址（如：`http://localhost:11434/v1`）

4. 输入股票代码并运行分析

## 🎯 模型选择建议

### 根据任务类型选择

| 任务类型 | 推荐模型 | 说明 |
|---------|---------|------|
| 快速测试 | smollm2:135m | 超轻量，秒级响应 |
| 日常分析 | deepseek-r1:7b | 平衡性能和速度 |
| 中文股票 | qwen2.5:7b | 中文理解能力强 |
| 深度分析 | deepseek-r1:32b | 推理能力卓越 |
| 综合分析 | llama3.1:8b | 通用能力强 |

### 根据硬件配置选择

| 显存大小 | 推荐模型规模 | 示例模型 |
|---------|------------|---------|
| 4-8GB | <2B参数 | smollm2:135m, deepseek-r1:1.5b |
| 8-16GB | 7-8B参数 | deepseek-r1:7b, qwen2.5:7b |
| 16-24GB | 14B参数 | deepseek-r1:14b, qwen2.5:14b |
| 24-48GB | 32B参数 | deepseek-r1:32b, qwen2.5:32b |
| 48GB+ | 70B+参数 | deepseek-r1:70b, llama3.1:70b |

### CPU运行（无GPU）

Ollama也可以在CPU上运行，但速度较慢：
- 推荐使用小模型：smollm2:135m, deepseek-r1:1.5b
- 设置较短的上下文长度
- 适合测试和轻量任务

## 🔧 高级配置

### 自定义模型参数

```python
from tradingagents.llm_adapters import ChatOllama

# 创建自定义配置的Ollama客户端
llm = ChatOllama(
    model="deepseek-r1:7b",
    base_url="http://localhost:11434/v1",
    temperature=0.1,      # 降低随机性
    max_tokens=2000,      # 最大生成长度
    top_p=0.9,            # 核采样
    frequency_penalty=0.0, # 频率惩罚
    presence_penalty=0.0   # 存在惩罚
)
```

### 多模型组合策略

```python
# 使用不同规模的模型处理不同任务
config = {
    "llm_provider": "ollama",
    "deep_think_llm": "deepseek-r1:32b",  # 复杂推理用大模型
    "quick_think_llm": "deepseek-r1:7b",  # 简单任务用小模型
    "backend_url": "http://localhost:11434/v1",
}
```

### 性能优化

1. **启用GPU加速**：
   - 确保安装了CUDA驱动
   - Ollama会自动检测并使用GPU

2. **增加上下文长度**：
   ```bash
   # 设置更大的上下文窗口
   ollama run deepseek-r1:7b --ctx-size 8192
   ```

3. **并行处理**：
   ```bash
   # 允许同时处理多个请求
   OLLAMA_NUM_PARALLEL=4 ollama serve
   ```

## 🐛 常见问题

### 1. 连接失败

**问题**: 无法连接到Ollama服务器

**解决方案**:
```bash
# 检查Ollama是否运行
ollama list

# 重启Ollama服务
# Windows: 在系统托盘右键点击Ollama图标 -> Restart
# Linux/Mac: 
sudo systemctl restart ollama
```

### 2. 模型不存在

**问题**: `model 'xxx' not found`

**解决方案**:
```bash
# 下载模型
ollama pull deepseek-r1:7b

# 确认模型已下载
ollama list
```

### 3. 显存不足

**问题**: CUDA out of memory

**解决方案**:
- 使用更小的模型（如7B而不是32B）
- 减少并发请求数量
- 使用CPU运行：
  ```bash
  OLLAMA_CUDA_VISIBLE_DEVICES="" ollama serve
  ```

### 4. 响应速度慢

**问题**: 模型响应太慢

**解决方案**:
- 使用更小的模型
- 减少max_tokens参数
- 确保GPU正在被使用
- 升级硬件配置

### 5. 远程服务器访问

**问题**: 无法访问远程Ollama服务器

**解决方案**:
```bash
# 启动Ollama时绑定所有网络接口
OLLAMA_HOST=0.0.0.0:11434 ollama serve

# 检查防火墙规则
sudo ufw allow 11434/tcp
```

## 📚 支持的模型列表

TradingAgents-CN已预配置支持以下Ollama模型：

### DeepSeek-R1系列（推理专家）
- `deepseek-r1:1.5b` - 轻量级推理
- `deepseek-r1:7b` - 平衡推理
- `deepseek-r1:8b` - 增强推理
- `deepseek-r1:14b` - 高级推理
- `deepseek-r1:32b` - 旗舰推理
- `deepseek-r1:70b` - 顶级推理

### Qwen系列（中文专家）
- `qwen2.5:0.5b` - 超轻量中文
- `qwen2.5:1.5b` - 轻量中文
- `qwen2.5:3b` - 中等中文
- `qwen2.5:7b` - 平衡中文
- `qwen2.5:14b` - 高级中文
- `qwen2.5:32b` - 旗舰中文
- `qwen2.5:72b` - 顶级中文

### Llama系列（通用专家）
- `llama3.1:8b` - Meta最新8B
- `llama3.1:70b` - Meta最新70B
- `llama3.1:405b` - Meta顶级模型

### 其他模型
- `gemma2:2b/9b/27b` - Google开源
- `mistral:7b` - Mistral AI
- `mixtral:8x7b/8x22b` - MoE架构
- `phi3:3.8b/14b` - Microsoft
- `smollm2:135m/360m/1.7b` - 超轻量

## 🔗 相关资源

- [Ollama官网](https://ollama.com/)
- [Ollama GitHub](https://github.com/ollama/ollama)
- [模型库](https://ollama.com/library)
- [TradingAgents-CN文档](https://github.com/yourusername/TradingAgents-CN)

## 💡 最佳实践

1. **从小模型开始**: 先用7B模型测试，确认可用后再尝试大模型
2. **监控资源使用**: 使用 `nvidia-smi` 监控GPU使用情况
3. **合理选择模型**: 根据任务复杂度选择合适规模的模型
4. **定期更新**: 使用 `ollama pull` 更新模型到最新版本
5. **备份配置**: 保存有效的配置文件供日后使用

## 🎉 开始使用

现在你已经准备好使用Ollama进行股票分析了！

```bash
# 快速开始
ollama pull deepseek-r1:7b
python -m cli.main analyze AAPL --provider ollama --model deepseek-r1:7b
```

祝你分析愉快！🚀
