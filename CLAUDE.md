# My Skill Agent — Project Context

## 아키텍처 개요
- 오케스트레이터가 `skills/` 디렉토리를 자동 스캔
- 각 스킬 폴더의 `SKILL.md` 기반으로 에이전트 자동 라우팅
- 새 스킬 추가 = 새 폴더 + `SKILL.md` 파일만 생성하면 끝

## 디렉토리 구조
```
my-skill-agent/
├── CLAUDE.md              # 프로젝트 컨텍스트 (이 파일)
├── AGENTS.md              # 멀티 에이전트 정의
├── skills/
│   ├── summarize/SKILL.md
│   ├── translate/SKILL.md
│   └── code-review/SKILL.md
├── orchestrator.py        # 라우팅 + 실행 로직
├── main.py                # 진입점
├── requirements.txt
└── README.md
```

## 개발 규칙
- 스킬 추가 시 `skills/{name}/SKILL.md` 형식 준수
- 오케스트레이터 코드 수정 없이 스킬 확장 가능해야 함
- 모든 스킬은 Purpose / Trigger / Instructions / Output Format 섹션 포함

## 환경 변수
- `ANTHROPIC_API_KEY` 필수
