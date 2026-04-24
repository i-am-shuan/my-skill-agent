# Agents Definition

## Orchestrator Agent
- **역할**: 사용자 입력을 분석해 가장 적합한 스킬을 선택
- **입력**: 사용자 자연어 요청
- **출력**: 선택된 스킬 이름 (단일 문자열)
- **모델**: claude-sonnet-4-20250514
- **전략**: skills/ 디렉토리의 모든 SKILL.md를 읽어 컨텍스트로 활용

## Executor Agent
- **역할**: 선택된 SKILL.md를 system prompt로 사용해 실제 작업 수행
- **입력**: 사용자 요청 + SKILL.md 내용 (system)
- **출력**: 스킬에 정의된 Output Format에 맞는 응답
- **모델**: claude-sonnet-4-20250514

## 에이전트 흐름
```
사용자 입력
    ↓
[Orchestrator] — skills/ 스캔 → 스킬 선택
    ↓
[Executor] — SKILL.md를 system prompt로 주입 → 결과 생성
    ↓
사용자 출력
```

## 스킬 확장 방법
새 스킬을 추가하려면:
1. `skills/{skill-name}/` 디렉토리 생성
2. `SKILL.md` 작성 (Purpose / Trigger / Instructions / Output Format)
3. 코드 변경 없이 자동으로 오케스트레이터에 반영됨
