# 💻 AI 코드 리뷰어 (Streamlit + Ollama, 무료/로컬)
import ollama
import streamlit as st

st.set_page_config(page_title="AI 코드 리뷰어", page_icon="💻", layout="centered")
st.title("💻 AI 코드 리뷰어")
st.caption("내 컴퓨터에서 돌아가는 AI가 코드를 분석해요. (키 불필요)")


def get_installed_models():
    """내 컴퓨터에 설치된 Ollama 모델 목록을 가져옵니다."""
    try:
        return [m.model for m in ollama.list().models]
    except Exception:
        return []


with st.sidebar:
    st.header("⚙️ 설정")
    installed = get_installed_models()
    if installed:
        model = st.selectbox("모델 선택", installed)
    else:
        model = st.text_input("Ollama 모델 이름", value="qwen2.5-coder:3b")
        st.warning("설치된 모델을 찾지 못했어요. Ollama가 실행 중인지, ollama pull로 모델을 받았는지 확인해 주세요.")

uploaded_file = st.file_uploader("분석할 코드 파일 업로드", type=["py", "js", "html", "css", "java", "c", "cpp", "ts"])

if uploaded_file is not None:
    code_content = uploaded_file.read().decode("utf-8", errors="replace")
    ext = uploaded_file.name.split(".")[-1]
    with st.expander("업로드한 코드 보기"):
        st.code(code_content, language=ext)

    if st.button("리뷰 요청하기"):
        prompt = f"""너는 시니어 소프트웨어 엔지니어야. 아래 [코드]를 분석해서 한국어로 간결하게 피드백을 줘.
1. 버그 및 에러 가능성
2. 가독성과 성능 개선 제안

[코드]:
{code_content}
"""
        try:
            st.subheader("📝 리뷰 결과")
            box = st.empty()
            text = ""
            for chunk in ollama.chat(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                stream=True,
            ):
                text += chunk["message"]["content"]
                box.markdown(text)
        except Exception as e:
            st.error(f"오류: {e}")
            st.info("Ollama가 실행 중인지, 모델을 받았는지(ollama pull) 확인해 주세요.")
else:
    st.info("코드 파일을 업로드하고 '리뷰 요청하기'를 눌러주세요.")
