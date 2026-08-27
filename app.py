"""
어떤 수보다 6 작은 수 — 문자와 식 도입부 5분짜리 수업도구

※ 이 파일은 AI에게 명세서를 주고 받은 '첫 결과물'입니다. 손대지 않았습니다.
   명세서를 지켰는지 대조해 보십시오. README.md에 명세서가 있습니다.
"""

import streamlit as st
import sympy as sp
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
    convert_xor,
)

st.title("어떤 수보다 6 작은 수")
st.write("어떤 수를 **n**이라고 할 때, **n보다 6 작은 수**를 식으로 써 보세요.")

n = sp.Symbol("n")
정답 = n - 6

# 학생이 쓰는 대로 읽는다: 6n → 6*n,  n^2 → n**2
변환 = standard_transformations + (implicit_multiplication_application, convert_xor)


# ★ 여기부터 ★ ─────────────────────────────────────────────
# 고칠 곳입니다. 이 줄부터 아래 "여기까지" 줄까지 마우스로 긁고 Ctrl+I 를 누르세요.

식 = st.text_input("식을 입력하세요", placeholder="예: n+1", max_chars=30)

if 식:
    try:
        학생식 = parse_expr(식, local_dict={"n": n}, transformations=변환)
    except Exception:
        st.warning("식을 읽을 수 없습니다. 다시 써 주세요.")
    else:
        if 학생식.free_symbols - {n}:
            st.warning("n 말고 다른 문자가 들어 있습니다. n으로 써 주세요.")
        elif sp.simplify(학생식 - 정답) == 0:
            st.success("정답입니다! 🎉")
        else:
            st.error(f"틀렸습니다. 정답은 {정답} 입니다.")

# ★ 여기까지 ★ ─────────────────────────────────────────────


with st.sidebar:
    st.caption("이번 시간에 내가 써 본 식")
    for s in st.session_state.get("기록", []):
        st.write(f"- {s}")
