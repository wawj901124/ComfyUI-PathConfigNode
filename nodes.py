# ComfyUI 路径配置节点 - 纯中文界面（插件文件夹英文）
# 功能：配置路径并输出绝对路径，直接对接视频目录等需要路径输入的节点
# 零第三方依赖 | 跨Windows/macOS/Linux | 路径智能转换（绝对/相对/~/跨平台）
import os

class 路径配置节点:
    """
    ComfyUI 纯中文节点：配置路径并输出绝对路径
    核心特性：
    1. 路径智能兼容：支持绝对/相对路径、macOS/Linux ~符号，自动转为绝对路径
    2. 无缝对接：输出标准字符串，可直接连接所有需要目录/路径输入的节点
    3. 中文界面：输入项、提示语、输出端全中文，零学习成本
    4. 轻量高效：纯Python内置模块，无任何第三方依赖，加载速度快
    输入：目标路径（支持所有主流路径写法）
    输出：输出路径（标准化绝对路径字符串）
    """
    # 节点分类（与视频工具节点同分类，方便查找）
    CATEGORY = "视频工具/路径配置"
    # 节点画布/菜单栏显示名称（纯中文）
    DISPLAY_NAME = "路径配置节点"

    @classmethod
    def INPUT_TYPES(cls):
        """定义输入端参数（全中文配置，带详细悬浮提示）"""
        return {
            "required": {
                "目标路径": (
                    "STRING",
                    {
                        "default": "",
                        "label": "目标路径",
                        "description": "填写需要配置的路径，支持：\n"
                                       "Windows：D:\\视频文件夹 / ./本地视频 / ../上级目录\n"
                                       "macOS/Linux：~/视频 / /home/xxx/视频 / ./videos\n"
                                       "自动解析~符号，所有路径统一转为绝对路径"
                    }
                ),
            }
        }

    # 输出类型：标准字符串（适配ComfyUI所有路径输入节点）
    RETURN_TYPES = ("STRING",)
    # 输出端显示名称（纯中文，画布中输出口标签）
    RETURN_NAMES = ("输出路径",)
    # ComfyUI固定核心执行方法
    FUNCTION = "运行"
    # 节点执行模式（默认CPU，无需占用GPU资源）
    OUTPUT_NODE = True

    def 运行(self, 目标路径):
        """核心执行逻辑：路径清洗→智能转换→返回标准化绝对路径"""
        # 1. 路径清洗：去除首尾空格，防止用户误输入空格导致路径识别失败
        清洗后的路径 = 目标路径.strip()
        if not 清洗后的路径:
            raise ValueError("[路径配置节点] 错误：请填写目标路径！")

        # 2. 跨平台路径智能转换：解析~符号 + 统一转为绝对路径（核心）
        # expanduser：解析macOS/Linux的~为用户主目录，Windows无影响
        # abspath：将相对/绝对路径统一转为绝对路径，避免路径歧义
        绝对路径 = os.path.abspath(os.path.expanduser(清洗后的路径))

        # 可选：取消注释可开启路径存在校验（支持配置未创建的路径则保留注释）
        # if not os.path.exists(绝对路径):
        #     raise FileNotFoundError(f"[路径配置节点] 错误：路径不存在！\n绝对路径：{绝对路径}")

        # ComfyUI强制要求：返回元组类型（即使单个输出）
        return (绝对路径,)

# ===================== ComfyUI 节点注册（固定规范）=====================
NODE_CLASS_MAPPINGS = {
    "路径配置节点": 路径配置节点
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "路径配置节点": "路径配置节点"
}