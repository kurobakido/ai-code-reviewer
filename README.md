# 💻 AI 코드 리뷰어

코드 파일을 업로드하면 AI가 버그와 개선점을 분석해 주는 Streamlit 앱입니다.

🔗 **데모**: https://ai-code-reviewer-haenxzeuytaejabpjweuja.streamlit.app/

## 결과 화면

![결과 화면](images/result.png)

## 주요 기능

- 코드 파일 업로드 (py, js, html, css, java, c, cpp, ts)
- 버그 가능성과 가독성·성능 개선 제안
- 답변을 실시간으로 보여주는 스트리밍 출력
- 서버가 바쁠 때 자동 재시도, 사용 가능한 모델 선택

## 사용 방법

1. 앱에 접속합니다.
2. 왼쪽 사이드바에 Gemini API 키를 입력합니다. 키는 [Google AI Studio](https://aistudio.google.com)에서 무료로 발급받을 수 있고, 저장되지 않으며 현재 세션에서만 사용됩니다.
3. 분석할 코드 파일을 업로드하고 **리뷰 요청하기**를 누릅니다.

## 로컬 실행

```bash
pip install -r requirements.txt
streamlit run app.py
```

## 기술 스택

- Python, Streamlit
- Google Gemini API (`google-genai`)
