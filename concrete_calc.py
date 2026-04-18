# concrete_calc.py
# 混凝土配比计算器

def check_mix_proportion(cement, water, sand, gravel, water_cement_ratio=None):
    """
    检查混凝土配比是否合适
    参数说明：
    - cement: 水泥用量（公斤/立方米）
    - water: 用水量（公斤/立方米）
    - sand: 砂用量（公斤/立方米）
    - gravel: 石子用量（公斤/立方米）
    """

    # 如果提供了水灰比，就计算用水量
    if water_cement_ratio:
        water = water_cement_ratio * cement

    # 1. 计算实际水灰比
    actual_wc = water / cement if cement > 0 else 0

    # 2. 计算砂率
    total_aggregate = sand + gravel
    sand_ratio = sand / total_aggregate if total_aggregate > 0 else 0

    # 3. 判断结果
    warnings = []
    suggestions = []

    # 检查水灰比（普通混凝土通常在0.4-0.65之间）
    if actual_wc < 0.4:
        warnings.append(f"水灰比 {actual_wc:.2f} 偏低，混凝土可能过干，流动性差")
        suggestions.append("建议增加用水量或减少水泥用量，或添加减水剂")
    elif actual_wc > 0.65:
        warnings.append(f"水灰比 {actual_wc:.2f} 偏高，强度可能不足")
        suggestions.append("建议降低用水量或增加水泥用量")
    else:
        suggestions.append(f"水灰比 {actual_wc:.2f} 在合理范围内")

    # 检查砂率（通常在30%-45%之间）
    if sand_ratio < 0.3:
        warnings.append(f"砂率 {sand_ratio:.1%} 偏低，混凝土可能离析")
        suggestions.append("建议增加砂的用量")
    elif sand_ratio > 0.45:
        warnings.append(f"砂率 {sand_ratio:.1%} 偏高，可能浪费水泥")
        suggestions.append("建议适当减少砂的用量")
    else:
        suggestions.append(f"砂率 {sand_ratio:.1%} 在合理范围内")

    # 估算强度（粗略估算：强度≈ 0.5/水灰比 * 42.5，简化公式）
    estimated_strength = int(0.5 / actual_wc * 42.5) if actual_wc > 0 else 0
    estimated_strength = min(estimated_strength, 60)  # 最高不超过C60

    # 返回结果
    return {
        "water_cement_ratio": round(actual_wc, 3),
        "sand_ratio": round(sand_ratio * 100, 1),
        "estimated_strength": estimated_strength,
        "is_ok": len(warnings) == 0,
        "warnings": warnings,
        "suggestions": suggestions
    }


# 测试代码（运行时可看到效果）
if __name__ == "__main__":
    # 测试一组数据
    result = check_mix_proportion(
        cement=350,  # 水泥350kg
        water=175,  # 水175kg
        sand=650,  # 砂650kg
        gravel=1150  # 石子1150kg
    )

    print("=" * 40)
    print("混凝土配比计算结果")
    print("=" * 40)
    print(f"水灰比: {result['water_cement_ratio']}")
    print(f"砂率: {result['sand_ratio']}%")
    print(f"预估强度: C{result['estimated_strength']}")
    print(f"状态: {'✅ 合格' if result['is_ok'] else '⚠️ 需调整'}")
    print("\n提示:")
    for s in result['suggestions']:
        print(f"  • {s}")
    if result['warnings']:
        print("\n警告:")
        for w in result['warnings']:
            print(f"  • {w}")