# 🤖 Self-Routing Multi-Agent System with SKILL.md

> **SKILL.md 파일 하나로 에이전트를 추가하는 Self-Routing 멀티 에이전트 시스템**  
> 코드 수정 없이 `.md` 파일만 추가하면 새로운 AI 에이전트가 자동으로 활성화됩니다.

---

## ✨ 핵심 아이디어

최근 AI 에이전트 생태계에서 **SKILL.md** 기반의 에이전트 설계가 표준으로 자리잡고 있습니다.  
Claude Code, Cursor, Gemini CLI 등 주요 AI 도구들이 이 포맷을 공통으로 지원합니다.

이 프로젝트는 그 컨셉을 직접 구현한 **경량 멀티 에이전트 시스템**입니다:

```
사용자: "이 코드 좀 봐줘"
    ↓
[Orchestrator Agent] — skills/ 디렉토리 스캔 → "code-review" 선택
    ↓
[Executor Agent] — code-review/SKILL.md를 system prompt로 주입 → 리뷰 생성
    ↓
사용자: 🔍 코드 리뷰 결과 수신
```

---

## 📁 프로젝트 구조

```
my-skill-agent/
├── CLAUDE.md                    # 프로젝트 컨텍스트 (Claude Code 메모리)
├── AGENTS.md                    # 에이전트 역할 정의
├── main.py                      # CLI 진입점
├── orchestrator.py              # 라우팅 + 실행 로직
├── requirements.txt
├── .gitignore
└── skills/
    ├── summarize/
    │   └── SKILL.md             # 문서 요약 에이전트
    ├── translate/
    │   └── SKILL.md             # 번역 에이전트
    └── code-review/
        └── SKILL.md             # 코드 리뷰 에이전트
```

---

## 🏗️ 아키텍처

```
┌─────────────────────────────────────────────────┐
│                  main.py (CLI)                   │
└─────────────────────┬───────────────────────────┘
                      │ user_input
┌─────────────────────▼───────────────────────────┐
│             orchestrator.run()                   │
│                                                  │
│  ① load_skills()                                 │
│     └─ skills/**/SKILL.md 자동 탐색              │
│                                                  │
│  ② route()  ← Orchestrator Agent                │
│     └─ 스킬 목록 + 사용자 입력 → Claude API      │
│     └─ 최적 스킬 이름 반환                       │
│                                                  │
│  ③ execute()  ← Executor Agent                  │
│     └─ SKILL.md → system prompt                  │
│     └─ 사용자 입력 → user message                │
│     └─ 결과 반환                                 │
└─────────────────────────────────────────────────┘
```

### 왜 2-Agent 구조인가?

| 단계 | 에이전트 | 역할 |
|------|----------|------|
| 1단계 | Orchestrator | 사용자 의도 파악 + 스킬 라우팅 |
| 2단계 | Executor | 선택된 SKILL.md 기반 작업 수행 |

오케스트레이터와 익스큐터를 분리함으로써:
- 라우팅 로직과 실행 로직의 관심사를 분리
- 스킬 추가 시 오케스트레이터는 자동으로 인식 (코드 수정 불필요)
- 각 스킬은 독립적인 system prompt로 동작해 간섭 없음

---

## 🚀 빠른 시작

### 1. 클론 및 설치

```bash
git clone https://github.com/YOUR_USERNAME/my-skill-agent.git
cd my-skill-agent

python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

pip install -r requirements.txt
```

### 2. API 키 설정

```bash
export ANTHROPIC_API_KEY="sk-ant-..."
```

> 💡 `.env` 파일 사용 시 `python-dotenv`를 추가로 설치하세요.

### 3. 실행

**대화형 모드**
```bash
python main.py
```

**단일 실행 모드**
```bash
python main.py "이 텍스트 요약해줘: [긴 텍스트...]"
python main.py "Hello, how are you? 한국어로 번역해줘"
python main.py "이 코드 리뷰해줘: def add(a,b): return a+b"
```

---

## 💬 사용 예시

```
╔══════════════════════════════════════════════════╗
║      Self-Routing Multi-Agent System             ║
╚══════════════════════════════════════════════════╝

💬 입력 > 이 글 요약해줘: 인공지능은 컴퓨터 과학의 한 분야로...

🤖 선택된 스킬: [summarize]
──────────────────────────────────────────────────
📋 요약

- 인공지능은 컴퓨터 과학의 핵심 분야로 기계 학습을 포함
- 딥러닝 기술의 발전으로 자연어 처리 및 이미지 인식이 비약적으로 향상
- 현재 의료, 금융, 제조 등 다양한 산업 분야에서 실용적으로 활용 중

💡 한 줄 결론: AI는 특정 분야를 넘어 전 산업의 핵심 인프라로 자리잡고 있다.
──────────────────────────────────────────────────
```

---

## ➕ 새 스킬 추가하기

새 에이전트를 추가하는 방법은 **폴더와 SKILL.md 파일 생성**이 전부입니다.

```bash
mkdir skills/sentiment-analysis
```

```markdown
# skills/sentiment-analysis/SKILL.md

## Purpose
텍스트의 감정(긍정/부정/중립)을 분석합니다.

## Trigger
- "감정 분석", "sentiment", "긍정인지 부정인지"

## Instructions
1. 텍스트 전체의 어조와 단어를 분석한다
2. 긍정/부정/중립 비율을 계산한다
3. 핵심 감정 키워드를 추출한다

## Output Format
**😊 감정 분석 결과**

- 전체 감정: [긍정 / 부정 / 중립]
- 긍정 비율: XX%
- 핵심 키워드: [키워드1, 키워드2]
```

**코드 수정 없이** 바로 인식됩니다:

```bash
python main.py "이 리뷰 감정 분석해줘: 정말 별로였어요..."
# 🤖 선택된 스킬: [sentiment-analysis]
```

---

## 🛠️ SKILL.md 작성 가이드

모든 스킬은 아래 4개 섹션을 포함해야 합니다:

| 섹션 | 필수 | 설명 |
|------|------|------|
| `## Purpose` | ✅ | 이 스킬이 하는 일을 한 문장으로 |
| `## Trigger` | ✅ | 언제 이 스킬을 선택할지 (라우팅 힌트) |
| `## Instructions` | ✅ | 수행 방법 단계별 기술 |
| `## Output Format` | ✅ | 응답 형식 정의 |

> 💡 **Trigger 섹션**이 라우팅 정확도를 결정합니다.  
> 구체적인 키워드와 예시를 많이 넣을수록 Orchestrator가 정확하게 선택합니다.

---

## 🔧 커스터마이징

### 모델 변경

`orchestrator.py`의 `MODEL` 상수를 수정:

```python
MODEL = "claude-opus-4-20250514"   # 더 강력한 모델
MODEL = "claude-haiku-4-5-20251001"  # 더 빠르고 저렴한 모델
```

### 스킬 디렉토리 변경

```python
output = run(user_input, skill_dir="my-custom-skills/")
```

---

## 📚 관련 개념

- **Harness Engineering**: AI 에이전트의 입출력과 실행 흐름을 제어하는 구조
- **SKILL.md**: 에이전트 행동을 마크다운으로 정의하는 범용 포맷
- **Self-Routing**: 에이전트 스스로 적합한 스킬을 선택하는 패턴
- **CLAUDE.md / AGENTS.md**: Claude Code의 프로젝트 컨텍스트 파일

---

## 📄 라이선스

MIT License

---

> 이 프로젝트는 [블로그 포스팅](https://your-blog.tistory.com)의 실습 예제입니다.  
> 더 많은 LLMOps / AI Engineering 콘텐츠는 블로그를 참고해주세요.
