"""
orchestrator.py
----------------
SKILL.md 파일을 자동 탐색하고, 사용자 입력에 맞는 스킬을 선택해 실행하는
Self-Routing Multi-Agent Orchestrator.
"""

import os
import glob
from anthropic import Anthropic

client = Anthropic()
MODEL = "claude-sonnet-4-20250514"


def load_skills(skill_dir: str = "skills/") -> dict[str, str]:
    """
    skills/ 디렉토리를 재귀 탐색해 모든 SKILL.md를 로드한다.
    반환값: { "skill-name": "SKILL.md 내용" }
    """
    skills = {}
    pattern = os.path.join(skill_dir, "**", "SKILL.md")
    for path in glob.glob(pattern, recursive=True):
        skill_name = os.path.basename(os.path.dirname(path))
        with open(path, "r", encoding="utf-8") as f:
            skills[skill_name] = f.read()
    return skills


def route(user_input: str, skills: dict[str, str]) -> str:
    """
    Orchestrator Agent:
    사용자 입력과 스킬 목록을 분석해 가장 적합한 스킬 이름을 반환한다.
    """
    skill_descriptions = "\n\n".join(
        [f"=== {name} ===\n{content}" for name, content in skills.items()]
    )

    prompt = f"""아래는 사용 가능한 AI 스킬 목록입니다. 각 스킬의 SKILL.md를 참고하세요.

{skill_descriptions}

---

사용자 요청:
{user_input}

---

위 요청에 가장 적합한 스킬 이름 하나만 답하세요.
스킬 이름은 반드시 목록에 있는 것 중 하나여야 합니다: {list(skills.keys())}
스킬 이름만 출력하고, 다른 설명은 절대 추가하지 마세요."""

    response = client.messages.create(
        model=MODEL,
        max_tokens=50,
        messages=[{"role": "user", "content": prompt}],
    )
    chosen = response.content[0].text.strip().lower()

    # 응답이 목록에 없으면 가장 유사한 것으로 fallback
    for skill_name in skills.keys():
        if skill_name in chosen:
            return skill_name

    # 완전히 매칭 안 되면 첫 번째 스킬로 fallback
    fallback = list(skills.keys())[0]
    print(f"⚠️  스킬 매칭 실패 ('{chosen}'). '{fallback}'으로 대체합니다.")
    return fallback


def execute(user_input: str, skill_name: str, skill_content: str) -> str:
    """
    Executor Agent:
    선택된 SKILL.md를 system prompt로 주입해 실제 작업을 수행한다.
    """
    response = client.messages.create(
        model=MODEL,
        max_tokens=2048,
        system=skill_content,
        messages=[{"role": "user", "content": user_input}],
    )
    return response.content[0].text


def run(user_input: str, skill_dir: str = "skills/") -> dict:
    """
    전체 파이프라인 실행:
    1. 스킬 로드
    2. 라우팅 (스킬 선택)
    3. 실행 (스킬 기반 응답 생성)
    """
    if not user_input.strip():
        return {"error": "입력이 비어있습니다."}

    skills = load_skills(skill_dir)
    if not skills:
        return {"error": f"'{skill_dir}'에서 SKILL.md를 찾을 수 없습니다."}

    chosen_skill = route(user_input, skills)
    result = execute(user_input, chosen_skill, skills[chosen_skill])

    return {
        "input": user_input,
        "selected_skill": chosen_skill,
        "result": result,
    }
