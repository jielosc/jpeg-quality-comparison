import os
import numpy as np
from PIL import Image

def process_and_compress_image(image_path, qualities=[10, 30, 50, 70, 90, 100]):
    """
    读取图片，将其转换为像素矩阵，然后使用不同的 JPEG 质量参数进行压缩保存。
    """
    if not os.path.exists(image_path):
        print(f"Error: 找不到图片文件 '{image_path}'")
        return

    # 1. 读取图片
    print(f"正在读取图片: {image_path}")
    img = Image.open(image_path)
    
    # 2. 转化成像素矩阵 (NumPy 数组)
    pixel_matrix = np.array(img)
    print(f"成功转换为像素矩阵:")
    print(f"  - 矩阵形状 (Height, Width, Channels): {pixel_matrix.shape}")
    print(f"  - 数据类型: {pixel_matrix.dtype}")
    print(f"  - 矩阵示例 (前3x3像素):\n{pixel_matrix[:3, :3]}")
    
    # 3. 通过不同的 JPEG quality 压缩成不同的 jpg 图片
    # 我们用像素矩阵重新构建 PIL Image 对象以确保压缩是从矩阵开始的
    reconstructed_img = Image.fromarray(pixel_matrix)
    
    # 获取文件名和扩展名
    base_name, _ = os.path.splitext(image_path)
    
    print("\n开始进行不同质量的 JPEG 压缩:")
    for quality in qualities:
        output_filename = f"{base_name}_quality_{quality}.jpg"
        
        # 保存图片，通过 quality 参数指定 JPEG 压缩质量 (1-100)
        reconstructed_img.save(output_filename, format="JPEG", quality=quality)
        
        # 获取压缩后的文件大小
        file_size_kb = os.path.getsize(output_filename) / 1024
        print(f"  - Quality {quality:3d} -> 已保存至 {output_filename} (文件大小: {file_size_kb:.2f} KB)")

if __name__ == "__main__":
    # 目标图片路径
    target_image = "pexels-triemli-28777400.jpg"
    process_and_compress_image(target_image)
