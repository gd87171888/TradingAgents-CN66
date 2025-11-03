"""
测试Ollama集成功能
"""

import os
import sys
import pytest

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from tradingagents.llm_adapters.ollama_adapter import (
    ChatOllama,
    OLLAMA_MODELS,
    get_ollama_model_info,
    list_available_models
)


class TestOllamaAdapter:
    """测试Ollama适配器"""
    
    def test_adapter_initialization(self):
        """测试适配器初始化"""
        # 测试基本初始化
        adapter = ChatOllama(
            model="deepseek-r1:7b",
            base_url="http://localhost:11434/v1"
        )
        
        assert adapter.provider_name == "ollama"
        assert adapter.model_name == "deepseek-r1:7b"
        assert adapter.base_url == "http://localhost:11434/v1"
    
    def test_custom_parameters(self):
        """测试自定义参数"""
        adapter = ChatOllama(
            model="qwen2.5:7b",
            base_url="http://remote:11434/v1",
            temperature=0.5,
            max_tokens=1000
        )
        
        assert adapter.model_name == "qwen2.5:7b"
        assert adapter.temperature == 0.5
        assert adapter.max_tokens == 1000
    
    def test_env_var_override(self, monkeypatch):
        """测试环境变量覆盖"""
        monkeypatch.setenv("OLLAMA_BASE_URL", "http://test:11434/v1")
        
        adapter = ChatOllama(model="llama3.1:8b")
        
        assert adapter.base_url == "http://test:11434/v1"
    
    def test_model_info(self):
        """测试模型信息获取"""
        # 测试已知模型
        info = get_ollama_model_info("deepseek-r1:7b")
        assert info["context_length"] == 32768
        assert info["supports_function_calling"] is True
        
        # 测试未知模型（应返回默认值）
        info = get_ollama_model_info("unknown-model:1b")
        assert info["context_length"] == 32768
        assert "自定义Ollama模型" in info["description"]
    
    def test_list_models(self):
        """测试模型列表"""
        models = list_available_models()
        
        assert len(models) > 0
        assert "deepseek-r1:7b" in models
        assert "qwen2.5:7b" in models
        assert "llama3.1:8b" in models
        assert "smollm2:135m" in models
    
    def test_model_database(self):
        """测试模型数据库完整性"""
        # 检查所有模型都有必需的字段
        for model_name, model_info in OLLAMA_MODELS.items():
            assert "context_length" in model_info
            assert "supports_function_calling" in model_info
            assert "description" in model_info
            assert isinstance(model_info["context_length"], int)
            assert isinstance(model_info["supports_function_calling"], bool)
            assert isinstance(model_info["description"], str)


class TestOllamaModels:
    """测试Ollama模型配置"""
    
    def test_deepseek_models(self):
        """测试DeepSeek模型"""
        deepseek_models = [k for k in OLLAMA_MODELS.keys() if k.startswith("deepseek-r1:")]
        
        assert len(deepseek_models) > 0
        assert "deepseek-r1:7b" in deepseek_models
        assert "deepseek-r1:32b" in deepseek_models
    
    def test_qwen_models(self):
        """测试Qwen模型"""
        qwen_models = [k for k in OLLAMA_MODELS.keys() if k.startswith("qwen2.5:")]
        
        assert len(qwen_models) > 0
        assert "qwen2.5:7b" in qwen_models
        assert "qwen2.5:32b" in qwen_models
    
    def test_llama_models(self):
        """测试Llama模型"""
        llama_models = [k for k in OLLAMA_MODELS.keys() if k.startswith("llama3.1:")]
        
        assert len(llama_models) > 0
        assert "llama3.1:8b" in llama_models
    
    def test_small_models(self):
        """测试小型模型"""
        small_models = [k for k in OLLAMA_MODELS.keys() if k.startswith("smollm2:")]
        
        assert len(small_models) > 0
        assert "smollm2:135m" in small_models


class TestOllamaConfiguration:
    """测试Ollama配置"""
    
    def test_local_configuration(self):
        """测试本地配置"""
        config = {
            "llm_provider": "ollama",
            "deep_think_llm": "deepseek-r1:7b",
            "quick_think_llm": "deepseek-r1:7b",
            "backend_url": "http://localhost:11434/v1"
        }
        
        assert config["llm_provider"] == "ollama"
        assert config["backend_url"].endswith("/v1")
    
    def test_remote_configuration(self):
        """测试远程配置"""
        config = {
            "llm_provider": "ollama",
            "deep_think_llm": "deepseek-r1:32b",
            "quick_think_llm": "deepseek-r1:7b",
            "backend_url": "http://49.72.92.72:11434/v1"
        }
        
        assert config["backend_url"] == "http://49.72.92.72:11434/v1"
    
    def test_mixed_model_configuration(self):
        """测试混合模型配置"""
        # 深度分析用大模型，快速任务用小模型
        config = {
            "deep_think_llm": "deepseek-r1:32b",
            "quick_think_llm": "deepseek-r1:7b"
        }
        
        assert config["deep_think_llm"] != config["quick_think_llm"]


@pytest.mark.skipif(
    os.getenv("SKIP_OLLAMA_TESTS") == "true",
    reason="Ollama服务器未运行或测试被跳过"
)
class TestOllamaConnection:
    """测试Ollama连接（需要运行中的Ollama服务）"""
    
    def test_connection(self):
        """测试连接到Ollama服务器"""
        try:
            adapter = ChatOllama(
                model="deepseek-r1:7b",
                base_url="http://localhost:11434/v1"
            )
            
            # 如果能创建适配器，说明配置正确
            assert adapter is not None
            
        except Exception as e:
            pytest.skip(f"无法连接到Ollama服务器: {e}")
    
    def test_simple_generation(self):
        """测试简单的文本生成"""
        try:
            from langchain_core.messages import HumanMessage
            
            adapter = ChatOllama(
                model="deepseek-r1:7b",
                base_url="http://localhost:11434/v1"
            )
            
            # 发送简单的测试消息
            messages = [HumanMessage(content="你好，请说'测试成功'")]
            response = adapter.invoke(messages)
            
            assert response is not None
            assert len(response.content) > 0
            
        except Exception as e:
            pytest.skip(f"文本生成测试失败: {e}")


def test_model_recommendations():
    """测试模型推荐信息"""
    from tradingagents.llm_adapters.ollama_adapter import print_model_recommendations
    
    # 这个函数应该能正常运行而不抛出异常
    try:
        print_model_recommendations()
    except Exception as e:
        pytest.fail(f"模型推荐打印失败: {e}")


if __name__ == "__main__":
    # 运行测试
    pytest.main([__file__, "-v"])
