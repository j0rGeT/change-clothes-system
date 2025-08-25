import streamlit as st
import requests
import cv2
import numpy as np
from PIL import Image
import io
import base64

# 设置页面标题
st.set_page_config(page_title="AI换装系统", page_icon="👗", layout="wide")

# 标题和说明
st.title("👗 AI智能换装系统")
st.markdown("""
上传您的照片，选择想要的服装，AI将为您生成换装后的图片！
""")

# 初始化session state
if 'uploaded_image' not in st.session_state:
    st.session_state.uploaded_image = None
if 'processed_image' not in st.session_state:
    st.session_state.processed_image = None

# 服装选项
clothing_options = {
    "商务西装": "professional business suit",
    "休闲T恤": "casual t-shirt",
    "连衣裙": "elegant dress",
    "运动装": "sportswear",
    "晚礼服": "evening gown",
    "牛仔裤": "jeans and casual top"
}

def call_qwen_image_edit(original_image, prompt):
    """调用Qwen图像编辑模型"""
    # 这里需要替换为实际的Qwen API端点
    # 假设API接受base64编码的图像和文本提示
    
    # 将图像转换为base64
    buffered = io.BytesIO()
    original_image.save(buffered, format="PNG")
    img_str = base64.b64encode(buffered.getvalue()).decode()
    
    # 构建API请求（这里需要根据实际的API文档调整）
    api_url = "https://api.example.com/qwen-image-edit"  # 替换为实际API地址
    
    payload = {
        "image": img_str,
        "prompt": prompt,
        "model": "qwen-image-edit"
    }
    
    try:
        response = requests.post(api_url, json=payload, timeout=30)
        if response.status_code == 200:
            result = response.json()
            # 假设返回的是base64编码的图像
            if 'image' in result:
                image_data = base64.b64decode(result['image'])
                return Image.open(io.BytesIO(image_data))
        return None
    except Exception as e:
        st.error(f"API调用失败: {e}")
        return None

def process_image(uploaded_file, clothing_choice):
    """处理图像并调用AI模型"""
    # 读取上传的图像
    image = Image.open(uploaded_file)
    
    # 构建提示词
    prompt = f"Change the person's clothing to {clothing_options[clothing_choice]}. Keep the person's face and body shape unchanged, only modify the clothing."
    
    # 调用AI模型
    with st.spinner("AI正在为您换装..."):
        result_image = call_qwen_image_edit(image, prompt)
    
    return result_image

# 侧边栏 - 上传图像和选择服装
with st.sidebar:
    st.header("📷 上传照片")
    uploaded_file = st.file_uploader(
        "选择一张人物照片",
        type=['png', 'jpg', 'jpeg'],
        help="请上传清晰的人物正面照片"
    )
    
    if uploaded_file:
        st.session_state.uploaded_image = Image.open(uploaded_file)
        st.image(st.session_state.uploaded_image, caption="原始照片", use_column_width=True)
    
    st.header("👔 选择服装")
    selected_clothing = st.selectbox(
        "选择您想要的服装风格",
        options=list(clothing_options.keys())
    )
    
    process_button = st.button("🚀 开始换装", type="primary")

# 主内容区域
col1, col2 = st.columns(2)

with col1:
    st.subheader("原始照片")
    if st.session_state.uploaded_image:
        st.image(st.session_state.uploaded_image, use_column_width=True)
    else:
        st.info("请在左侧上传照片")

with col2:
    st.subheader("换装结果")
    if process_button and st.session_state.uploaded_image:
        result = process_image(uploaded_file, selected_clothing)
        if result:
            st.session_state.processed_image = result
            st.image(result, caption=f"{selected_clothing}风格", use_column_width=True)
            
            # 提供下载按钮
            buf = io.BytesIO()
            result.save(buf, format="PNG")
            byte_im = buf.getvalue()
            
            st.download_button(
                label="📥 下载换装结果",
                data=byte_im,
                file_name=f"outfit_change_{selected_clothing}.png",
                mime="image/png"
            )
        else:
            st.error("换装处理失败，请重试")
    elif st.session_state.processed_image:
        st.image(st.session_state.processed_image, use_column_width=True)
    else:
        st.info("点击'开始换装'按钮查看结果")

# 使用说明
with st.expander("ℹ️ 使用说明"):
    st.markdown("""
    1. **上传照片**: 选择一张清晰的人物正面照片
    2. **选择服装**: 从下拉菜单中选择您想要的服装风格
    3. **开始换装**: 点击按钮，AI将为您生成换装后的图片
    4. **下载结果**: 满意后可以下载生成的图片
    
    **提示**: 
    - 照片中人物应该清晰可见
    - 选择与原始服装差异较大的风格效果更明显
    - 处理时间可能需要几秒钟
    """)

# 注意事项
st.warning("⚠️ 注意: 当前使用的是模拟API调用，需要替换为真实的Qwen图像编辑API端点")