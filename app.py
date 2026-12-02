# 💻 AI 코드 리뷰어 (Streamlit + Gemini 무료, 방문자 키 입력 방식)
import time
from google import genai
import streamlit as st

st.set_page_config(page_title="AI 코드 리뷰어", page_icon="💻", layout="centered")
st.title("💻 AI 코드 리뷰어")
st.caption("코드 파일을 업로드하면 버그와 개선점을 분석해 드려요.")

DEFAULT_MODEL = "gemini-3.8-flash"
MAX_TRIES = 2


@st.cache_data(show_spinner=False)
def get_models(key: str):
    client = genai.Client(api_key=key)
    names = []
    for m in client.models.list():
        actions = getattr(m, "supported_actions", None) or []
        if "generateContent" in actions:
            names.append(m.name.replace("models/", ""))
    names.sort(key=lambda n: (0 if "lite" in n else 1 if "flash" in n else 2, n))
    return names


with st.sidebar:
    st.header("🔐 설정")
    api_key = st.text_input(
        "Gemini API 키",
        type="password",
        help="키는 저장되지 않고 이 브라우저 세션에서만 사용돼요.",
    )
    st.markdown("키가 없다면 [Google AI Studio](https://aistudio.google.com)에서 무료로 발급받을 수 있어요.")

    model = DEFAULT_MODEL
    if api_key:
        try:
            models = get_models(api_key)
            if models:
                index = models.index(DEFAULT_MODEL) if DEFAULT_MODEL in models else 0
                model = st.selectbox("모델 선택", models, index=index,
                                     help="서버가 바쁘면 lite가 들어간 모델을 골라보세요.")
        except Exception as e:
            st.warning(f"모델 목록을 불러오지 못했어요. 키를 확인해 주세요. ({e})")

uploaded_file = st.file_uploader("분석할 코드 파일 업로드", type=["py", "js", "html", "css", "java", "c", "cpp", "ts"])

if uploaded_file is not None:
    code_content = uploaded_file.read().decode("utf-8", errors="replace")
    ext = uploaded_file.name.split(".")[-1]
    with st.expander("업로드한 코드 보기"):
        st.code(code_content, language=ext)

    if st.button("리뷰 요청하기"):
        if not api_key:
            st.warning("왼쪽 사이드바에 Gemini API 키를 입력하고 Enter를 눌러주세요.")
        else:
            client = genai.Client(api_key=api_key)
            prompt = f"""너는 친절한 시니어 개발자야. 아래 [코드]를 분석해서 자연스러운 한국어 존댓말로 간결하게 피드백을 줘.
1. 버그 및 에러 가능성
2. 가독성과 성능 개선 제안

[코드]:
{code_content}
"""
            st.subheader("📝 리뷰 결과")
            box = st.empty()
            status = st.empty()
            done = False
            last_error = None

            for attempt in range(1, MAX_TRIES + 1):
                try:
                    text = ""
                    for chunk in client.models.generate_content_stream(model=model, contents=prompt):
                        text += chunk.text or ""
                        box.markdown(text)
                    status.empty()
                    done = True
                    break
                except Exception as e:
                    last_error = e
                    msg = str(e)
                    if "503" in msg or "UNAVAILABLE" in msg or "429" in msg:
                        status.info(f"서버가 바빠요. 다시 시도 중... ({model}, {attempt}/{MAX_TRIES})")
                        time.sleep(2)
                    else:
                        break

            if not done:
                status.empty()
                st.error(f"오류: {last_error}")
                st.info("계속 바쁘면 사이드바에서 다른 모델(lite 등)을 골라 다시 눌러보세요.")
else:
    st.info("코드 파일을 업로드하고 '리뷰 요청하기'를 눌러주세요.")