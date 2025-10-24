"""
自动下载和安装 Sandboxie-Plus
"""
import os
import subprocess
import urllib.request
import json
import tempfile
import sys


def get_latest_sandboxie_url():
    """从GitHub获取最新版本的Sandboxie下载链接"""
    api_url = "https://api.github.com/repos/sandboxie-plus/Sandboxie/releases/latest"
    
    try:
        print("正在获取最新版本信息...")
        with urllib.request.urlopen(api_url) as response:
            data = json.loads(response.read().decode())
            
        # 查找64位安装包
        for asset in data['assets']:
            if 'x64' in asset['name'] and asset['name'].endswith('.exe'):
                return asset['browser_download_url'], asset['name']
        
        return None, None
    except Exception as e:
        print(f"获取版本信息失败: {e}")
        return None, None


def download_sandboxie(url, filename):
    """下载Sandboxie安装包"""
    temp_dir = tempfile.gettempdir()
    file_path = os.path.join(temp_dir, filename)
    
    if os.path.exists(file_path):
        print(f"安装包已存在: {file_path}")
        return file_path
    
    print(f"正在下载: {filename}")
    print("这可能需要几分钟，请稍候...")
    
    try:
        urllib.request.urlretrieve(url, file_path)
        print(f"下载完成: {file_path}")
        return file_path
    except Exception as e:
        print(f"下载失败: {e}")
        return None


def install_sandboxie(installer_path):
    """安装Sandboxie（需要管理员权限）"""
    print("\n" + "="*60)
    print("准备安装 Sandboxie-Plus")
    print("="*60)
    print("\n注意：安装需要管理员权限！")
    print("请在UAC提示时点击'是'允许安装。\n")
    
    input("按回车键开始安装...")
    
    try:
        # 使用runas以管理员权限运行
        subprocess.run(
            ['powershell', '-Command', f'Start-Process -FilePath "{installer_path}" -Verb RunAs -Wait'],
            check=True
        )
        print("\n安装完成！")
        return True
    except Exception as e:
        print(f"\n安装失败: {e}")
        return False


def check_sandboxie_installed():
    """检查Sandboxie是否已安装"""
    paths = [
        r"C:\Program Files\Sandboxie-Plus\Start.exe",
        r"C:\Program Files (x86)\Sandboxie-Plus\Start.exe",
    ]
    
    for path in paths:
        if os.path.exists(path):
            return path
    
    return None


def main():
    print("="*60)
    print("    Sandboxie-Plus 自动安装工具")
    print("="*60)
    print("    Author: https://xoxome.online")
    print("="*60)
    print()
    
    # 检查是否已安装
    existing = check_sandboxie_installed()
    if existing:
        print(f"✓ Sandboxie-Plus 已安装: {existing}")
        print("\n无需重复安装。")
        input("\n按回车键退出...")
        return
    
    print("✗ 未检测到 Sandboxie-Plus")
    print()
    
    # 获取下载链接
    url, filename = get_latest_sandboxie_url()
    
    if not url:
        print("无法获取下载链接。")
        print("请手动访问: https://github.com/sandboxie-plus/Sandboxie/releases/latest")
        input("\n按回车键退出...")
        return
    
    print(f"最新版本: {filename}")
    print(f"下载地址: {url}")
    print()
    
    choice = input("是否自动下载并安装？(Y/N): ")
    if choice.lower() != 'y':
        print("已取消。")
        return
    
    # 下载
    installer = download_sandboxie(url, filename)
    if not installer:
        return
    
    # 安装
    if install_sandboxie(installer):
        print("\n" + "="*60)
        print("安装成功！")
        print("="*60)
        print("\n现在可以运行 1.py 使用 Sandboxie 功能了。")
        
        # 询问是否删除安装包
        delete = input("\n是否删除安装包？(Y/N): ")
        if delete.lower() == 'y':
            try:
                os.remove(installer)
                print("已删除安装包。")
            except:
                pass
    
    input("\n按回车键退出...")


if __name__ == "__main__":
    main()

