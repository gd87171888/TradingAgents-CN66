"""
Ollama OpenAI兼容适配器
为Ollama本地大模型提供OpenAI兼容接口支持
支持DeepSeek-R1、Qwen、Llama等主流开源模型
"""

import os
import time
from typing import Any, Dict, List, Optional
from langchain_core.messages import BaseMessage
from langchain_core.outputs import ChatResult
from langchain_openai import ChatOpenAI
from langchain_core.callbacks import CallbackManagerForLLMRun

# 导入统一日志系统
from tradingagents.utils.logging_init import setup_llm_logging

# 导入日志模块
from tradingagents.utils.logging_manager import get_logger
logger = get_logger('agents')
logger = setup_llm_logging()

# 导入token跟踪器
try:
    from tradingagents.config.config_manager import token_tracker
    TOKEN_TRACKING_ENABLED = True
    logger.info("✅ Token跟踪功能已启用")
except ImportError:
    TOKEN_TRACKING_ENABLED = False
    logger.warning("⚠️ Token跟踪功能未启用")


class ChatOllama(ChatOpenAI):
    """
    Ollama OpenAI兼容适配器
    使用Ollama本地部署的大模型，支持OpenAI兼容API
    
    特点：
    - 本地部署，数据隐私安全
    - 支持多种开源模型（DeepSeek-R1、Qwen、Llama等）
    - 完全离线运行，无需外网
    - OpenAI兼容接口，无缝集成
    """
    
    def __init__(
        self,
        model: str = "deepseek-r1:7b",
        base_url: Optional[str] = None,
        api_key: Optional[str] = None,
        temperature: float = 0.1,
        max_tokens: Optional[int] = None,
        **kwargs
    ):
        """
        初始化Ollama适配器
        
        Args:
            model: Ollama模型名称（如：deepseek-r1:7b, qwen2.5:7b, llama3.1:8b）
            base_url: Ollama服务器地址（默认：http://localhost:11434/v1）
            api_key: API密钥（Ollama默认不需要，但为了兼容可以设置为"ollama"）
            temperature: 温度参数（0.0-1.0，越低越确定）
            max_tokens: 最大生成token数
            **kwargs: 其他参数
        """
        
        # 在父类初始化前先缓存元信息到私有属性
        object.__setattr__(self, "_provider_name", "ollama")
        object.__setattr__(self, "_model_name_alias", model)
        
        # 获取Ollama服务器地址
        if base_url is None:
            base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434/v1")
        
        # Ollama通常不需要API密钥，但为了兼容OpenAI接口，设置一个默认值
        if api_key is None:
            api_key = os.getenv("OLLAMA_API_KEY", "ollama")
        
        logger.info(f"🦙 [Ollama] 初始化Ollama适配器")
        logger.info(f"   模型: {model}")
        logger.info(f"   服务器: {base_url}")
        
        # 设置OpenAI兼容参数
        openai_kwargs = {
            "model": model,
            "api_key": api_key,
            "base_url": base_url,
            "temperature": temperature,
            "max_tokens": max_tokens,
            **kwargs
        }
        
        # 初始化父类
        super().__init__(**openai_kwargs)
        
        # 再次确保元信息存在
        object.__setattr__(self, "_provider_name", "ollama")
        object.__setattr__(self, "_model_name_alias", model)
        
        logger.info(f"✅ [Ollama] 适配器初始化成功")
    
    @property
    def provider_name(self) -> str:
        """返回提供商名称"""
        return getattr(self, "_provider_name", "ollama")
    
    @property
    def ollama_base_url(self) -> str:
        """返回Ollama服务器地址"""
        return self.openai_api_base if hasattr(self, 'openai_api_base') else "unknown"
    
    def _generate(
        self,
        messages: List[BaseMessage],
        stop: Optional[List[str]] = None,
        run_manager: Optional[CallbackManagerForLLMRun] = None,
        **kwargs: Any,
    ) -> ChatResult:
        """
        生成聊天响应，并记录token使用量
        """
        
        # 记录开始时间
        start_time = time.time()
        
        try:
            # 调用父类生成方法
            result = super()._generate(messages, stop, run_manager, **kwargs)
            
            # 记录token使用
            self._track_token_usage(result, kwargs, start_time)
            
            return result
        except Exception as e:
            logger.error(f"❌ [Ollama] 生成响应失败: {e}")
            logger.error(f"   请检查Ollama服务是否正常运行")
            logger.error(f"   模型: {self.model_name}")
            logger.error(f"   服务器: {self.ollama_base_url}")
            raise
    
    def _track_token_usage(self, result: ChatResult, kwargs: Dict, start_time: float):
        """记录token使用量并输出日志"""
        if not TOKEN_TRACKING_ENABLED:
            return
        
        try:
            # 统计token信息
            usage = getattr(result, "usage_metadata", None)
            total_tokens = usage.get("total_tokens") if usage else None
            prompt_tokens = usage.get("input_tokens") if usage else None
            completion_tokens = usage.get("output_tokens") if usage else None
            
            elapsed = time.time() - start_time
            
            logger.info(
                f"📊 [Ollama] Token使用 - "
                f"模型: {self.model_name}, "
                f"总tokens: {total_tokens}, "
                f"提示: {prompt_tokens}, "
                f"补全: {completion_tokens}, "
                f"用时: {elapsed:.2f}s"
            )
            
            # Ollama是本地部署，成本为0
            logger.info(f"💰 [Ollama] 成本: ¥0.00 (本地部署)")
            
        except Exception as e:
            logger.warning(f"⚠️ [Ollama] Token跟踪记录失败: {e}")


# Ollama支持的热门模型配置
OLLAMA_MODELS = {
    # DeepSeek-R1系列（推理能力强）
    "deepseek-r1:1.5b": {
        "context_length": 32768,
        "supports_function_calling": True,
        "description": "DeepSeek-R1 1.5B - 轻量级推理模型，适合快速分析"
    },
    "deepseek-r1:7b": {
        "context_length": 32768,
        "supports_function_calling": True,
        "description": "DeepSeek-R1 7B - 平衡性能和速度的推理模型"
    },
    "deepseek-r1:8b": {
        "context_length": 32768,
        "supports_function_calling": True,
        "description": "DeepSeek-R1 8B - 推理能力更强"
    },
    "deepseek-r1:14b": {
        "context_length": 32768,
        "supports_function_calling": True,
        "description": "DeepSeek-R1 14B - 高性能推理模型"
    },
    "deepseek-r1:32b": {
        "context_length": 32768,
        "supports_function_calling": True,
        "description": "DeepSeek-R1 32B - 旗舰级推理模型，性能卓越"
    },
    "deepseek-r1:70b": {
        "context_length": 32768,
        "supports_function_calling": True,
        "description": "DeepSeek-R1 70B - 最强推理能力"
    },
    
    # Qwen系列（阿里通义千问）
    "qwen2.5:0.5b": {
        "context_length": 32768,
        "supports_function_calling": True,
        "description": "Qwen 2.5 0.5B - 超轻量级中文模型"
    },
    "qwen2.5:1.5b": {
        "context_length": 32768,
        "supports_function_calling": True,
        "description": "Qwen 2.5 1.5B - 轻量级中文模型"
    },
    "qwen2.5:3b": {
        "context_length": 32768,
        "supports_function_calling": True,
        "description": "Qwen 2.5 3B - 中文优化模型"
    },
    "qwen2.5:7b": {
        "context_length": 32768,
        "supports_function_calling": True,
        "description": "Qwen 2.5 7B - 平衡性能，中文表现优秀"
    },
    "qwen2.5:14b": {
        "context_length": 32768,
        "supports_function_calling": True,
        "description": "Qwen 2.5 14B - 高性能中文模型"
    },
    "qwen2.5:32b": {
        "context_length": 32768,
        "supports_function_calling": True,
        "description": "Qwen 2.5 32B - 旗舰级中文模型"
    },
    "qwen2.5:72b": {
        "context_length": 32768,
        "supports_function_calling": True,
        "description": "Qwen 2.5 72B - 最强中文能力"
    },
    
    # Llama系列（Meta开源）
    "llama3.1:8b": {
        "context_length": 128000,
        "supports_function_calling": True,
        "description": "Llama 3.1 8B - Meta最新开源模型"
    },
    "llama3.1:70b": {
        "context_length": 128000,
        "supports_function_calling": True,
        "description": "Llama 3.1 70B - 高性能开源模型"
    },
    "llama3.1:405b": {
        "context_length": 128000,
        "supports_function_calling": True,
        "description": "Llama 3.1 405B - 最强开源模型"
    },
    
    # Gemma系列（Google开源）
    "gemma2:2b": {
        "context_length": 8192,
        "supports_function_calling": True,
        "description": "Gemma 2 2B - Google轻量级模型"
    },
    "gemma2:9b": {
        "context_length": 8192,
        "supports_function_calling": True,
        "description": "Gemma 2 9B - Google中等规模模型"
    },
    "gemma2:27b": {
        "context_length": 8192,
        "supports_function_calling": True,
        "description": "Gemma 2 27B - Google高性能模型"
    },
    
    # SmolLM系列（HuggingFace轻量级）
    "smollm2:135m": {
        "context_length": 2048,
        "supports_function_calling": False,
        "description": "SmolLM2 135M - 超轻量级模型，适合快速测试"
    },
    "smollm2:360m": {
        "context_length": 2048,
        "supports_function_calling": False,
        "description": "SmolLM2 360M - 轻量级模型"
    },
    "smollm2:1.7b": {
        "context_length": 2048,
        "supports_function_calling": True,
        "description": "SmolLM2 1.7B - 轻量但能力不错"
    },
    
    # Mistral系列（Mistral AI）
    "mistral:7b": {
        "context_length": 32768,
        "supports_function_calling": True,
        "description": "Mistral 7B - 高性能欧洲模型"
    },
    "mixtral:8x7b": {
        "context_length": 32768,
        "supports_function_calling": True,
        "description": "Mixtral 8x7B - MoE架构，性能强大"
    },
    "mixtral:8x22b": {
        "context_length": 65536,
        "supports_function_calling": True,
        "description": "Mixtral 8x22B - 旗舰级MoE模型"
    },
    
    # Phi系列（Microsoft）
    "phi3:3.8b": {
        "context_length": 128000,
        "supports_function_calling": True,
        "description": "Phi-3 3.8B - 微软小型强模型"
    },
    "phi3:14b": {
        "context_length": 128000,
        "supports_function_calling": True,
        "description": "Phi-3 14B - 微软中等规模强模型"
    },
}


def get_ollama_model_info(model: str) -> Dict[str, Any]:
    """
    获取Ollama模型信息
    
    Args:
        model: 模型名称
    
    Returns:
        模型信息字典
    """
    return OLLAMA_MODELS.get(model, {
        "context_length": 32768,
        "supports_function_calling": True,
        "description": f"自定义Ollama模型: {model}"
    })


def list_available_models() -> List[str]:
    """列出所有预定义的Ollama模型"""
    return list(OLLAMA_MODELS.keys())


def print_model_recommendations():
    """打印模型推荐"""
    print("\n🦙 Ollama模型推荐：\n")
    
    print("💡 快速分析（低资源消耗）：")
    print("   - smollm2:135m       # 135M参数，适合快速测试")
    print("   - deepseek-r1:1.5b   # 1.5B参数，推理能力强")
    print("   - qwen2.5:1.5b       # 1.5B参数，中文优化\n")
    
    print("⚡ 平衡性能（推荐）：")
    print("   - deepseek-r1:7b     # 7B参数，推理+分析平衡")
    print("   - qwen2.5:7b         # 7B参数，中文表现优秀")
    print("   - llama3.1:8b        # 8B参数，通用能力强\n")
    
    print("🚀 高性能分析（高质量）：")
    print("   - deepseek-r1:32b    # 32B参数，旗舰级推理")
    print("   - qwen2.5:32b        # 32B参数，中文能力卓越")
    print("   - llama3.1:70b       # 70B参数，综合能力强\n")
    
    print("🏆 最强能力（需要强大硬件）：")
    print("   - deepseek-r1:70b    # 70B参数，最强推理")
    print("   - qwen2.5:72b        # 72B参数，最强中文")
    print("   - llama3.1:405b      # 405B参数，开源之巅\n")


if __name__ == "__main__":
    # 测试适配器初始化
    logger.info("🦙 测试Ollama适配器...")
    
    try:
        # 测试默认配置
        model = ChatOllama(model="deepseek-r1:7b")
        logger.info("✅ Ollama适配器初始化成功")
        logger.info(f"   提供商: {model.provider_name}")
        logger.info(f"   模型: {model.model_name}")
        
        # 打印模型推荐
        print_model_recommendations()
        
        # 列出所有支持的模型
        print(f"\n📋 共支持 {len(OLLAMA_MODELS)} 个预定义模型")
        print("   使用 list_available_models() 查看完整列表\n")
        
    except Exception as e:
        logger.error(f"❌ 测试失败: {e}")
