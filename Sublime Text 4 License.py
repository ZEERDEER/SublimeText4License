import os

def apply_patch():
    # === 配置区 ===
    target_exe = "sublime_text.exe"  # 这里填入你的文件名
    output_exe = "sublime_text_patched.exe"
    
    # 定义补丁列表 (查找序列, 替换序列, 补丁名称)
    patches = [
        # Patch 1: 跳转指令修改
        ("74 06 3B", "EB 06 3B", "Patch 1"),
        
        # Patch 2: 修改返回值为 0 (XOR EAX, EAX)
        ("89 F8 48 81 C4 38 02", "33 C0 48 81 C4 38 02", "Patch 2"),
        
        # Patch 3: NOP 掉函数调用
        ("E8 F4 7F 10 00", "90 90 90 90 90", "Patch 3"),
        
        # Patch 4: 修改函数开头
        ("41 57 41 56 41 54 56 57 53 48 83 EC 38 4C 89 CE 4C 89 C7 48 89 D3 49 89 CE 4C", 
         "90 90 41 56 41 54 56 57 53 48 83 EC 38 4C 89 CE 4C 89 C7 48 89 D3 49 89 CE 4C", "Patch 4")
    ]

    if not os.path.exists(target_exe):
        print(f"错误：找不到文件 '{target_exe}'。请确保脚本和 .exe 在同一个文件夹下。")
        return

    try:
        with open(target_exe, "rb") as f:
            data = bytearray(f.read())

        print(f"开始对 {target_exe} 应用补丁...\n")

        for search_hex, replace_hex, name in patches:
            # 将十六进制字符串转为字节序列
            search_bytes = bytes.fromhex(search_hex.replace(" ", ""))
            replace_bytes = bytes.fromhex(replace_hex.replace(" ", ""))

            # 查找位置
            index = data.find(search_bytes)
            
            if index != -1:
                # 执行替换
                data[index:index+len(replace_bytes)] = replace_bytes
                print(f"[成功] {name} 已应用 (位置: {hex(index)})")
            else:
                print(f"[跳过] {name} 未找到特征码（可能已经修改过或版本不符）")

        # 保存结果
        with open(output_exe, "wb") as f:
            f.write(data)
        
        print(f"\n全部操作完成！生成文件: {output_exe}")

    except Exception as e:
        print(f"处理过程中发生错误: {e}")

if __name__ == "__main__":
    apply_patch()
