import os
import shutil

source = r"dist\1.exe"
target = "风车多开器.exe"

if os.path.exists(source):
    shutil.copy2(source, target)
    print(f"✓ 已创建: {target}")
    print(f"  文件大小: {os.path.getsize(target):,} 字节")
else:
    print("✗ 源文件不存在")

