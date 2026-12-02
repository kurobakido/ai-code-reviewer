# 💻 AI 코드 리뷰어

코드 파일을 올리면 **내 컴퓨터에서 돌아가는 AI**가 버그 가능성과 개선점을 한국어로 알려주는 Streamlit 앱입니다.
[Ollama](https://ollama.com)로 모델을 로컬에서 실행하기 때문에 **API 키가 필요 없고, 코드가 외부로 전송되지 않습니다.**

## 기능
- `.py .js .html .css .java .c .cpp .ts` 파일 업로드
- 설치된 Ollama 모델 목록에서 선택 (없으면 모델 이름 직접 입력)
- 리뷰 결과를 실시간 스트리밍으로 표시
- 리뷰 관점: 1) 버그 및 에러 가능성 2) 가독성과 성능 개선 제안

## 실행 방법
1. [Ollama](https://ollama.com)를 설치하고 실행합니다.
2. 코드 분석용 모델을 받습니다. (예시)
   ```bash
   ollama pull qwen2.5-coder:3b
   ```
3. 패키지를 설치하고 앱을 실행합니다.
   ```bash
   pip install -r requirements.txt
   streamlit run app.py
   ```
4. 브라우저에서 열린 화면(보통 `http://localhost:8501`)에 코드 파일을 올리고 **리뷰 요청하기**를 누릅니다.

## 참고
- 내 컴퓨터의 Ollama를 사용하므로 **Streamlit Community Cloud 같은 웹 호스팅에서는 동작하지 않습니다.** 각자 컴퓨터에서 실행해 주세요.
- 작은 모델(3B)은 리뷰 품질이 제한적이라 **참고용**으로만 쓰세요.
- 매우 긴 코드는 모델이 한 번에 처리하지 못할 수 있습니다.
