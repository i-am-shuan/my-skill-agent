"""
main.py
--------
Self-Routing Multi-Agent System 진입점.
대화형 CLI 모드와 단일 실행 모드를 모두 지원합니다.

사용법:
  python main.py                    # 대화형 모드
  python main.py "이 글 요약해줘"    # 단일 실행 모드
"""

import sys
import os
from orchestrator import run


BANNER = """
╔══════════════════════════════════════════════════╗
║      Self-Routing Multi-Agent System             ║
║      powered by SKILL.md + Claude API            ║
╠══════════════════════════════════════════════════╣
║  사용 가능한 스킬: summarize / translate / code-review
║  종료: 'exit' 또는 Ctrl+C                        ║
╚══════════════════════════════════════════════════╝
"""


def check_api_key():
    """ANTHROPIC_API_KEY 환경변수 확인"""
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("❌ ANTHROPIC_API_KEY 환경변수가 설정되지 않았습니다.")
        print("   export ANTHROPIC_API_KEY='your-api-key'")
        sys.exit(1)


def print_result(output: dict):
    """결과 출력 포맷"""
    print(f"\n🤖 선택된 스킬: [{output['selected_skill']}]")
    print("─" * 50)
    print(output["result"])
    print("─" * 50 + "\n")


def single_mode(user_input: str):
    """단일 실행 모드"""
    print(f"🔍 입력: {user_input}\n")
    output = run(user_input)
    if "error" in output:
        print(f"❌ 오류: {output['error']}")
        sys.exit(1)
    print_result(output)


def interactive_mode():
    """대화형 CLI 모드"""
    print(BANNER)
    while True:
        try:
            user_input = input("💬 입력 > ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n👋 종료합니다.")
            break

        if not user_input:
            continue
        if user_input.lower() in ("exit", "quit", "종료"):
            print("👋 종료합니다.")
            break

        output = run(user_input)
        if "error" in output:
            print(f"❌ 오류: {output['error']}\n")
        else:
            print_result(output)


if __name__ == "__main__":
    check_api_key()

    if len(sys.argv) > 1:
        # 단일 실행 모드: python main.py "요청 내용"
        single_mode(" ".join(sys.argv[1:]))
    else:
        # 대화형 모드: python main.py
        interactive_mode()
