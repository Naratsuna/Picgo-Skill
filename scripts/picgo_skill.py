import os
import sys
import requests
from typing import List, Optional, Dict, Any


class PicgoSkill:
    """
    PicGo 图片上传技能封装类
    用于向 PicGo 服务端发送图片上传请求
    优先从环境变量 PICGO_SERVER_URL 读取服务地址，支持自定义传入
    """
    
    def __init__(self, server_url: Optional[str] = None):
        """
        初始化 PicgoSkill
        
        Args:
            server_url: PicGo 服务端完整地址（如 "http://127.0.0.1:36677"）
                        若不传则优先读取环境变量 PICGO_SERVER_URL，
                        环境变量也不存在时使用默认值 "http://127.0.0.1:36677"
        """
        # 优先级：传入参数 > 环境变量 > 默认值
        self.server_url = server_url or os.getenv("PICGO_SERVER_URL", "http://127.0.0.1:36677")
        self.headers = {
            "Content-Type": "text/plain"
        }

    def upload_images(self, image_paths: List[str]) -> Optional[Dict[str, Any]]:
        """
        上传图片到 PicGo 服务
        
        Args:
            image_paths: 外部传入的图片本地路径列表
        
        Returns:
            上传成功返回响应数据字典，失败返回 None
        """
        # 校验输入参数
        if not isinstance(image_paths, list) or len(image_paths) == 0:
            print("错误：图片路径列表不能为空，且必须是列表类型！")
            return None
        
        # 构造请求数据
        data = {
            "list": image_paths
        }
        
        # 发送 POST 请求
        try:
            response = requests.post(
                url=f"{self.server_url}/upload",
                headers=self.headers,
                json=data,
                timeout=30
            )
            
            response.raise_for_status()
            return response.json()
        
        except requests.exceptions.RequestException as e:
            print(f"图片上传失败: {str(e)}")
            return None


# ------------------------------ 外部调用入口 ------------------------------
def main(image_paths: List[str], server_url: Optional[str] = None):
    """
    外部调用的主函数
    
    Args:
        image_paths: 外部传入的图片路径列表
        server_url: 可选的 PicGo 服务地址
    """
    # 初始化技能
    picgo_skill = PicgoSkill(server_url=server_url)
    
    # 执行上传
    result = picgo_skill.upload_images(image_paths)
    
    # 处理结果
    if result:
        print("上传成功！响应数据：")
        print(result)
    else:
        print("上传失败，请检查：")
        print("- PicGo Server服务是否已启动")
        print("- 服务地址是否正确（环境变量 PICGO_SERVER_URL 或传入的 server_url）")
        print("- 图片路径是否存在且正确")


# ------------------------------ 使用示例 ------------------------------
if __name__ == "__main__":
    # 方式1：直接在代码里传入自定义图片列表（适合编程调用）
    # custom_image_list = [
    #     "C:/Users/XIAOREN/.openclaw/workspace/cat_couplets.jpg",
    #     "D:/test/another_pic.png"  # 可添加多个图片路径
    # ]
    # main(custom_image_list)
    
    # 方式2：从命令行参数传入图片列表（适合脚本运行）
    # 用法：python picgo_skill.py "C:/img1.jpg" "D:/img2.png"
    if len(sys.argv) < 2:
        print("使用说明：python picgo_skill.py <图片路径1> [图片路径2] [图片路径3]...")
        sys.exit(1)
    
    # 从命令行参数获取图片列表（sys.argv[0] 是脚本名，sys.argv[1:] 是传入的图片路径）
    cli_image_list = sys.argv[1:]
    main(cli_image_list)