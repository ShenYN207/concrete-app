# app.py - 简化测试版
import streamlit as st
from concrete_calc import check_mix_proportion

st.set_page_config(page_title="混凝土配比助手", page_icon="🏗️")
st.title("🏗️ 混凝土配比智能助手")
st.markdown("输入配比数据，获取专业建议")

# 创建两列布局
col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 材料用量")
    cement = st.number_input("水泥 (kg/m³)", min_value=200, max_value=600, value=350)
    water = st.number_input("水 (kg/m³)", min_value=100, max_value=250, value=175)

with col2:
    st.subheader("🏖️ 骨料用量")
    sand = st.number_input("砂 (kg/m³)", min_value=400, max_value=900, value=650)
    gravel = st.number_input("石子 (kg/m³)", min_value=800, max_value=1400, value=1150)

# 计算按钮
if st.button("🔍 分析配比", type="primary"):

    # 计算配比
    calc_result = check_mix_proportion(cement, water, sand, gravel)

    st.subheader("📐 计算结果")

    col_a, col_b, col_c = st.columns(3)
    with col_a:
        st.metric("水灰比", calc_result["water_cement_ratio"])
    with col_b:
        st.metric("砂率", f"{calc_result['sand_ratio']}%")
    with col_c:
        st.metric("预估强度", f"C{calc_result['estimated_strength']}")

    if calc_result["is_ok"]:
        st.success("✅ 配比基本合理")
    else:
        st.warning("⚠️ 配比需要调整")

    if calc_result["suggestions"]:
        st.info("💡 优化建议")
        for s in calc_result["suggestions"]:
            st.write(f"• {s}")

    if calc_result["warnings"]:
        st.error("⚠️ 注意事项")
        for w in calc_result["warnings"]:
            st.write(f"• {w}")

st.divider()
st.caption("提示：本工具仅供参考，实际施工请以专业试验为准。")