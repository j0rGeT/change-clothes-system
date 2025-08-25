# Qwen图像编辑API配置
# 需要根据实际的API服务进行配置

QWEN_API_CONFIG = {
    "base_url": "https://api.example.com",  # 替换为实际的API地址
    "endpoint": "/v1/images/edit",
    "model_name": "qwen-image-edit",
    "timeout": 30,
    "max_retries": 3
}

# 支持的服装类型和对应的提示词模板
CLOTHING_PROMPT_TEMPLATES = {
    "商务西装": "Change the person's clothing to a professional business suit. Keep the face and body unchanged, only modify the clothing to look formal and professional.",
    "休闲T恤": "Change the person's clothing to a casual t-shirt. Maintain the person's appearance but make the clothing casual and comfortable.",
    "连衣裙": "Change the person's clothing to an elegant dress. Keep the person's identity but transform the outfit into a beautiful dress.",
    "运动装": "Change the person's clothing to sportswear. Make the outfit look athletic and comfortable for sports activities.",
    "晚礼服": "Change the person's clothing to an evening gown. Create a formal, elegant evening wear outfit while preserving the person's features.",
    "牛仔裤": "Change the person's clothing to jeans and a casual top. Make the outfit look stylish yet comfortable for everyday wear."
}

# 图像处理参数
IMAGE_SETTINGS = {
    "max_size": (1024, 1024),  # 最大图像尺寸
    "quality": 95,             # 输出图像质量
    "format": "PNG"            # 输出格式
}