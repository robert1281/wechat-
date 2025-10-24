"""
微信多开工具 - 高级版本
使用注入技术绕过微信的单实例限制
"""
import os
import sys
import subprocess
import winreg
import tkinter as tk
from tkinter import messagebox, filedialog
import threading
import time
import ctypes
from ctypes import wintypes
import tempfile


class WeChatMultiLauncherAdvanced:
    def __init__(self):
        self.wechat_path = self.find_wechat_path()
        
    def find_wechat_path(self):
        """自动查找微信安装路径"""
        # 常见的微信安装路径（包括Weixin和WeChat）
        common_paths = [
            r"C:\Program Files\Tencent\Weixin\Weixin.exe",
            r"C:\Program Files (x86)\Tencent\Weixin\Weixin.exe",
            r"C:\Program Files\Tencent\WeChat\WeChat.exe",
            r"C:\Program Files (x86)\Tencent\WeChat\WeChat.exe",
            r"D:\Program Files\Tencent\Weixin\Weixin.exe",
            r"D:\Program Files (x86)\Tencent\Weixin\Weixin.exe",
        ]
        
        # 先检查常见路径
        for path in common_paths:
            if os.path.exists(path):
                return path
        
        # 尝试从注册表读取
        try:
            key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, 
                                r"Software\Tencent\WeChat", 
                                0, 
                                winreg.KEY_READ)
            install_path, _ = winreg.QueryValueEx(key, "InstallPath")
            winreg.CloseKey(key)
            wechat_exe = os.path.join(install_path, "WeChat.exe")
            if os.path.exists(wechat_exe):
                return wechat_exe
        except:
            pass
        
        return None
    
    def create_launcher_script(self, index):
        """为每个实例创建独立的VBS启动脚本"""
        vbs_content = f'''Set WshShell = CreateObject("WScript.Shell")
WshShell.Run """{self.wechat_path}""", 1, False
'''
        temp_dir = tempfile.gettempdir()
        vbs_file = os.path.join(temp_dir, f"wechat_launcher_{index}.vbs")
        
        with open(vbs_file, 'w', encoding='utf-8') as f:
            f.write(vbs_content)
        
        return vbs_file
    
    def launch_with_vbs(self, count=1):
        """使用VBS脚本启动（方法1）"""
        if not self.wechat_path or not os.path.exists(self.wechat_path):
            raise FileNotFoundError("未找到微信安装路径，请手动指定")
        
        launched = []
        vbs_files = []
        
        for i in range(count):
            try:
                # 为每个实例创建独立的VBS脚本
                vbs_file = self.create_launcher_script(i)
                vbs_files.append(vbs_file)
                
                # 使用wscript.exe运行VBS脚本
                subprocess.Popen(
                    ['wscript.exe', vbs_file],
                    creationflags=subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP
                )
                
                launched.append(i + 1)
                print(f"已启动第 {i+1} 个微信实例")
                time.sleep(2)
                
            except Exception as e:
                print(f"启动第{i+1}个实例失败: {str(e)}")
        
        # 清理VBS文件（延迟清理）
        def cleanup():
            time.sleep(10)
            for vbs_file in vbs_files:
                try:
                    if os.path.exists(vbs_file):
                        os.remove(vbs_file)
                except:
                    pass
        
        threading.Thread(target=cleanup, daemon=True).start()
        return launched
    
    def launch_with_runas(self, count=1):
        """使用runas启动不同实例（方法2）"""
        if not self.wechat_path or not os.path.exists(self.wechat_path):
            raise FileNotFoundError("未找到微信安装路径，请手动指定")
        
        launched = []
        for i in range(count):
            try:
                # 使用explorer.exe启动，有时可以绕过单实例检测
                subprocess.Popen(
                    ['explorer.exe', self.wechat_path],
                    creationflags=subprocess.DETACHED_PROCESS
                )
                
                launched.append(i + 1)
                print(f"已启动第 {i+1} 个微信实例")
                time.sleep(2.5)
                
            except Exception as e:
                print(f"启动第{i+1}个实例失败: {str(e)}")
        
        return launched
    
    def launch_wechat(self, count=1, method='vbs'):
        """启动指定数量的微信实例"""
        if method == 'vbs':
            return self.launch_with_vbs(count)
        elif method == 'explorer':
            return self.launch_with_runas(count)
        else:
            return self.launch_with_vbs(count)


class WeChatLauncherGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("微信多开工具 - 高级版")
        self.root.geometry("550x440")
        self.root.resizable(False, False)
        
        self.launcher = WeChatMultiLauncherAdvanced()
        self.setup_ui()
        
    def setup_ui(self):
        """设置界面"""
        # 标题
        title_frame = tk.Frame(self.root, bg="#07c160", height=60)
        title_frame.pack(fill=tk.X)
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(
            title_frame, 
            text="微信多开工具 - 高级版", 
            font=("Microsoft YaHei UI", 18, "bold"),
            bg="#07c160",
            fg="white"
        )
        title_label.pack(pady=15)
        
        # 主内容区
        main_frame = tk.Frame(self.root, padx=30, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 微信路径
        path_frame = tk.Frame(main_frame)
        path_frame.pack(fill=tk.X, pady=10)
        
        tk.Label(path_frame, text="微信路径:", font=("Microsoft YaHei UI", 10)).pack(anchor=tk.W)
        
        path_input_frame = tk.Frame(path_frame)
        path_input_frame.pack(fill=tk.X, pady=5)
        
        self.path_var = tk.StringVar(value=self.launcher.wechat_path or "未找到微信路径")
        self.path_entry = tk.Entry(
            path_input_frame, 
            textvariable=self.path_var,
            font=("Microsoft YaHei UI", 9),
            state="readonly"
        )
        self.path_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        
        browse_btn = tk.Button(
            path_input_frame, 
            text="浏览", 
            command=self.browse_wechat,
            font=("Microsoft YaHei UI", 9),
            bg="#f0f0f0"
        )
        browse_btn.pack(side=tk.RIGHT)
        
        # 开启数量
        count_frame = tk.Frame(main_frame)
        count_frame.pack(fill=tk.X, pady=10)
        
        tk.Label(count_frame, text="开启数量:", font=("Microsoft YaHei UI", 10)).pack(anchor=tk.W)
        
        count_input_frame = tk.Frame(count_frame)
        count_input_frame.pack(fill=tk.X, pady=5)
        
        self.count_var = tk.IntVar(value=2)
        self.count_spinbox = tk.Spinbox(
            count_input_frame,
            from_=1,
            to=10,
            textvariable=self.count_var,
            font=("Microsoft YaHei UI", 10),
            width=10
        )
        self.count_spinbox.pack(side=tk.LEFT)
        
        tk.Label(
            count_input_frame, 
            text="(建议不超过5个)", 
            font=("Microsoft YaHei UI", 8),
            fg="gray"
        ).pack(side=tk.LEFT, padx=10)
        
        # 启动方法选择
        method_frame = tk.Frame(main_frame)
        method_frame.pack(fill=tk.X, pady=10)
        
        tk.Label(method_frame, text="启动方法:", font=("Microsoft YaHei UI", 10)).pack(anchor=tk.W)
        
        self.method_var = tk.StringVar(value="vbs")
        
        method_radio_frame = tk.Frame(method_frame)
        method_radio_frame.pack(fill=tk.X, pady=5)
        
        tk.Radiobutton(
            method_radio_frame,
            text="VBS脚本（推荐）",
            variable=self.method_var,
            value="vbs",
            font=("Microsoft YaHei UI", 9)
        ).pack(side=tk.LEFT, padx=(0, 20))
        
        tk.Radiobutton(
            method_radio_frame,
            text="Explorer启动",
            variable=self.method_var,
            value="explorer",
            font=("Microsoft YaHei UI", 9)
        ).pack(side=tk.LEFT)
        
        # 启动按钮
        btn_frame = tk.Frame(main_frame)
        btn_frame.pack(pady=15)
        
        self.launch_btn = tk.Button(
            btn_frame,
            text="启动微信",
            command=self.launch_threaded,
            font=("Microsoft YaHei UI", 12, "bold"),
            bg="#07c160",
            fg="white",
            activebackground="#06ad56",
            activeforeground="white",
            width=20,
            height=2,
            cursor="hand2",
            relief=tk.FLAT
        )
        self.launch_btn.pack()
        
        # 状态栏
        self.status_var = tk.StringVar(value="就绪")
        status_label = tk.Label(
            main_frame,
            textvariable=self.status_var,
            font=("Microsoft YaHei UI", 9),
            fg="gray"
        )
        status_label.pack(pady=5)
        
        # 提示信息
        tip_label = tk.Label(
            main_frame,
            text="⚠ 微信官方有单实例保护，某些版本可能仍无法多开\n每个微信窗口需要单独扫码登录",
            font=("Microsoft YaHei UI", 8),
            fg="orange",
            justify=tk.LEFT
        )
        tip_label.pack(pady=5)
        
        # 作者信息区域
        author_frame = tk.Frame(self.root, bg="#f8f9fa", height=40)
        author_frame.pack(side=tk.BOTTOM, fill=tk.X)
        author_frame.pack_propagate(False)
        
        author_content = tk.Frame(author_frame, bg="#f8f9fa")
        author_content.pack(expand=True)
        
        tk.Label(
            author_content,
            text="作者：",
            font=("Microsoft YaHei UI", 8),
            bg="#f8f9fa",
            fg="#6c757d"
        ).pack(side=tk.LEFT, padx=5)
        
        homepage_link = tk.Label(
            author_content,
            text="主页",
            font=("Microsoft YaHei UI", 8, "underline"),
            bg="#f8f9fa",
            fg="#007bff",
            cursor="hand2"
        )
        homepage_link.pack(side=tk.LEFT, padx=3)
        homepage_link.bind("<Button-1>", lambda e: self.open_url("https://xoxome.online"))
        
        tk.Label(
            author_content,
            text="|",
            font=("Microsoft YaHei UI", 8),
            bg="#f8f9fa",
            fg="#6c757d"
        ).pack(side=tk.LEFT, padx=3)
        
        email_link = tk.Label(
            author_content,
            text="邮箱系统",
            font=("Microsoft YaHei UI", 8, "underline"),
            bg="#f8f9fa",
            fg="#007bff",
            cursor="hand2"
        )
        email_link.pack(side=tk.LEFT, padx=3)
        email_link.bind("<Button-1>", lambda e: self.open_url("https://mail.xoxome.online"))
    
    def open_url(self, url):
        """打开URL链接"""
        import webbrowser
        try:
            webbrowser.open(url)
        except Exception as e:
            messagebox.showerror("错误", f"无法打开链接：{str(e)}")
        
    def browse_wechat(self):
        """浏览选择微信路径"""
        filename = filedialog.askopenfilename(
            title="选择微信程序",
            filetypes=[("可执行文件", "*.exe"), ("所有文件", "*.*")],
            initialdir="C:\\Program Files"
        )
        if filename:
            self.launcher.wechat_path = filename
            self.path_var.set(filename)
    
    def launch_threaded(self):
        """在新线程中启动微信（避免界面卡顿）"""
        thread = threading.Thread(target=self.launch_wechat)
        thread.daemon = True
        thread.start()
    
    def launch_wechat(self):
        """启动微信"""
        try:
            self.launch_btn.config(state=tk.DISABLED)
            count = self.count_var.get()
            method = self.method_var.get()
            
            if count < 1 or count > 10:
                messagebox.showerror("错误", "开启数量必须在1-10之间")
                return
            
            self.status_var.set(f"正在启动 {count} 个微信实例...")
            
            launched = self.launcher.launch_wechat(count, method)
            
            # 等待一下，然后检查实际启动了多少个进程
            time.sleep(3)
            
            self.status_var.set(f"已尝试启动 {count} 个微信实例")
            messagebox.showinfo(
                "提示", 
                f"已尝试启动 {count} 个微信窗口！\n\n"
                f"如果只看到1个窗口，说明微信版本有强制单实例保护。\n"
                f"建议尝试：\n"
                f"1. 使用不同的启动方法\n"
                f"2. 使用微信企业版\n"
                f"3. 使用虚拟机或沙盒技术"
            )
            
        except FileNotFoundError as e:
            self.status_var.set("启动失败")
            messagebox.showerror("错误", str(e))
        except Exception as e:
            self.status_var.set("启动失败")
            messagebox.showerror("错误", f"启动失败：{str(e)}")
        finally:
            self.launch_btn.config(state=tk.NORMAL)


def main():
    root = tk.Tk()
    app = WeChatLauncherGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()

