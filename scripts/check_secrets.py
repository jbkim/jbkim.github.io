"""공개 저장소 비밀정보 검사. 발견 시 exit 1.

사용: python3 -I scripts/check_secrets.py [--staged | --all-history]
  기본: git 이 추적하거나 추적 예정인 작업 트리 파일 전체 검사
  --staged: 커밋 예정(staged) 파일만 (pre-commit 용)
  --all-history: 전체 커밋 이력 패치 검사
실제 비밀값 목록은 저장소 밖 파일(OPENMICROLAB_SECRET_VALUES, 기본 ~/.config/openmicrolab-blog/secret_values.txt)에서 읽고,
값 자체는 출력하지 않음. 파일이 없으면(CI 등) 패턴 검사만 함.
"""
import os, re, subprocess, sys
from pathlib import Path

BAD_NAMES = re.compile(r"(^|/)(wp-config\.php|users\.json|\.env)$|(^|/)wp-content/|(^|/)updraft/|\.(sql|sql\.gz|gz|zip)$", re.I)
PATTERNS = {
    "cloudinary_url": re.compile(rb"cloudinary://\d+:[^@\s'\"]+@"),
    "api_secret": re.compile(rb"api_secret['\"]?\s*[:=]\s*['\"][^'\"]{8,}"),
    "DB_PASSWORD": re.compile(rb"define\(\s*['\"]DB_PASSWORD"),
    "private_key": re.compile(rb"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "github_token": re.compile(rb"\bgh[pousr]_[A-Za-z0-9]{30,}"),
    "aws_key": re.compile(rb"\bAKIA[0-9A-Z]{16}\b"),
}

def git(*a):
    # core.quotePath=false: 한글 등 비ASCII 경로를 "\355..." 처럼 따옴표로 감싸지 않게
    return subprocess.run(["git", "-c", "core.quotePath=false", *a], capture_output=True, check=True).stdout

def secret_values():
    p = Path(os.environ.get("OPENMICROLAB_SECRET_VALUES", Path.home() / ".config/openmicrolab-blog/secret_values.txt"))
    if not p.is_file():
        return []
    return [l.strip().encode() for l in p.read_text().splitlines() if len(l.strip()) >= 6]

def scan(name, data, values, hits):
    if name and BAD_NAMES.search(name):
        hits.append(f"{name}: 금지 파일")
    for k, rx in PATTERNS.items():
        if rx.search(data):
            hits.append(f"{name or '(history)'}: {k} 패턴")
    for i, v in enumerate(values):
        if v in data:
            hits.append(f"{name or '(history)'}: 등록된 비밀값 #{i + 1} 포함")

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    values, hits = secret_values(), []
    if mode == "--all-history":
        scan("", git("log", "-p", "--all", "--binary"), values, hits)
        for n in git("log", "--all", "--name-only", "--pretty=format:").decode().split("\n"):
            if n and BAD_NAMES.search(n):
                hits.append(f"{n}: 이력에 금지 파일")
    else:
        checked = 0
        if mode == "--staged":
            names = git("diff", "--cached", "--name-only", "--diff-filter=ACMR", "-z").decode().split("\0")
        else:
            names = git("ls-files", "-co", "--exclude-standard", "-z").decode().split("\0")
        for n in filter(None, names):
            data = git("show", f":{n}") if mode == "--staged" else (Path(n).read_bytes() if Path(n).is_file() else b"")
            scan(n, data, values, hits)
            checked += 1
    if hits:
        print("비밀정보 검사 실패:")
        for h in sorted(set(hits)):
            print("  -", h)
        sys.exit(1)
    extra = f", 파일 {checked}개" if mode != "--all-history" else ""
    print(f"비밀정보 검사 통과 (등록 비밀값 {len(values)}개, 모드 {mode or 'worktree'}{extra})")

main()
