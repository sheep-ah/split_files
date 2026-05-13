#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
根据文件名自动分类文件

文件名格式：
客户id_姓名_客户名称_服务商名称_金额_日期.pdf

示例：
1741615236869001217_孟德伟_嘉兴嘉腾信息科技有限公司天津分公司_天津晨景信息技术有限公司_4914.97_2024-01-01.pdf

整理后目录结构：
客户名称/服务商名称/日期/文件.pdf
"""

import os
import shutil
from pathlib import Path

# 当前脚本所在目录
BASE_DIR = Path.cwd()

# 遍历当前目录所有 pdf 文件
for file_path in BASE_DIR.glob("*.pdf"):

    file_name = file_path.stem  # 不带 .pdf 的文件名

    try:
        # 按 "_" 拆分
        parts = file_name.split("_")

        # 校验格式
        if len(parts) < 6:
            print(f"❌ 文件名格式不正确，跳过: {file_path.name}")
            continue

        customer_id = parts[0]
        user_name = parts[1]
        customer_name = parts[2]
        provider_name = parts[3]
        amount = parts[4]
        date = parts[5][:7]

        # 创建三级目录
        target_dir = BASE_DIR / customer_name / provider_name / date
        target_dir.mkdir(parents=True, exist_ok=True)

        # 目标文件路径
        target_file = target_dir / file_path.name

        # 移动文件
        shutil.move(str(file_path), str(target_file))

        print(f"✅ 已移动: {file_path.name}")
        print(f"   -> {target_dir}")

    except Exception as e:
        print(f"❌ 处理失败: {file_path.name}")
        print(f"   原因: {e}")

print("\n🎉 文件整理完成")
