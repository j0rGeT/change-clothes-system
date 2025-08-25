# AI换装系统

基于Streamlit和Qwen图像编辑模型的智能换装系统。

## 功能特性

- 📷 上传人物照片
- 👗 选择多种服装风格
- 🤖 AI智能换装处理
- 📥 下载生成结果

## 安装依赖

```bash
pip install -r requirements.txt
```

## 运行应用

```bash
streamlit run app.py
```

## 配置说明

### Qwen API配置

1. 修改 `config.py` 中的 API 配置：
   ```python
   QWEN_API_CONFIG = {
       "base_url": "https://your-qwen-api-endpoint.com",
       "endpoint": "/v1/images/edit",
       "model_name": "qwen-image-edit",
       "timeout": 30,
       "max_retries": 3
   }
   ```

2. 根据实际的Qwen API文档调整请求格式

### 支持的服装风格

- 商务西装
- 休闲T恤  
- 连衣裙
- 运动装
- 晚礼服
- 牛仔裤

## API集成说明

当前实现使用了模拟的API调用，需要根据实际的Qwen图像编辑API进行以下修改：

1. **认证方式**: 添加API密钥或token认证
2. **请求格式**: 根据API文档调整JSON结构
3. **响应处理**: 根据API返回格式解析图像数据
4. **错误处理**: 添加适当的错误处理和重试机制

示例API请求格式（需要根据实际API调整）：

```python
payload = {
    "model": "qwen-image-edit",
    "image": "base64_encoded_image",
    "prompt": "clothing change prompt",
    "parameters": {
        "strength": 0.8,
        "guidance_scale": 7.5
    }
}
```

## 使用提示

- 上传清晰的人物正面照片效果最佳
- 选择与原始服装差异较大的风格
- 处理时间取决于API响应速度
- 确保网络连接稳定

## 注意事项

- 需要有效的Qwen图像编辑API访问权限
- 遵守API的使用条款和限制
- 处理个人照片时注意隐私保护