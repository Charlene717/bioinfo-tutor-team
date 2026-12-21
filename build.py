#!/usr/bin/env python3
"""從角色卡產生 Claude Code 子代理人檔，並打包 Claude 應用程式用的 zip。

用法（在倉庫根目錄執行）：

    python build.py            重新產生 agents/*.md、bioinfo-tutor.zip 與整合版 SKILL.md
    python build.py --check    只比對、不寫入；產物與來源不一致時以非 0 結束

唯一來源是 plugins/bioinfo-tutor-team/skills/bioinfo-tutor/ 底下的
SKILL.md、references/team-protocol.md 與 references/roles/*.md。
agents/*.md、bioinfo-tutor.zip 與 all-in-one/bioinfo-tutor/SKILL.md 都是產物，不要手改；改過來源就重跑，產物一起 commit。
只用 Python 標準函式庫，Windows、macOS、Linux 都能執行。
"""
from __future__ import annotations

import re
import sys
import zipfile
from pathlib import Path

SKILL_NAME = "bioinfo-tutor"
ROOT = Path(__file__).resolve().parent
PLUGIN = ROOT / "plugins" / "bioinfo-tutor-team"
SKILL_DIR = PLUGIN / "skills" / SKILL_NAME
ROLES_DIR = SKILL_DIR / "references" / "roles"
PROTOCOL = SKILL_DIR / "references" / "team-protocol.md"
AGENTS_DIR = PLUGIN / "agents"
ZIP_PATH = ROOT / (SKILL_NAME + ".zip")
ALL_IN_ONE = ROOT / "all-in-one" / SKILL_NAME / "SKILL.md"
ROLE_ORDER = [
    "concept-lecturer", "debug-coach", "quiz-master", "learning-tracker", "paper-reader", "path-planner",
    "foundations-expert", "genomics-expert", "scrna-expert", "spatial-expert", "multiomics-expert",
    "scllm-expert", "fact-checker",
]

SKIP_NAMES = {".DS_Store", "Thumbs.db", "desktop.ini"}
FIXED_TIME = (2026, 1, 1, 0, 0, 0)
HEADER = "<!-- 由 build.py 從 skills/bioinfo-tutor/references/roles/{name}.md 產生，不要手改 -->\n"
AGENT_KEYS = ("name", "description", "tools", "disallowedTools", "model")


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8").replace("\r\n", "\n")


def split_front(text: str) -> tuple[str, str] | None:
    m = re.match(r"---\n(.*?)\n---\n(.*)$", text, re.S)
    return (m.group(1), m.group(2)) if m else None


def field(front: str, key: str) -> str | None:
    m = re.search(r"^%s:[ \t]*(.*)$" % re.escape(key), front, re.M)
    if not m:
        return None
    v = m.group(1).strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        v = v[1:-1]
    return v


def build_agents(found: list[str]) -> dict[Path, str]:
    """回傳 {agents 檔路徑: 內容}。"""
    out: dict[Path, str] = {}
    if not PROTOCOL.is_file():
        found.append("找不到 references/team-protocol.md")
        return out
    protocol = read_text(PROTOCOL).strip()
    cards = sorted(ROLES_DIR.glob("*.md"))
    if not cards:
        found.append("references/roles/ 裡沒有角色卡")
    for card in cards:
        parts = split_front(read_text(card))
        if not parts:
            found.append("%s 沒有 frontmatter" % card.name)
            continue
        front, body = parts
        name = field(front, "name")
        if name != card.stem:
            found.append("%s 的 name 是 %r，必須和檔名相同" % (card.name, name))
            continue
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
            found.append("%s 的 name 只能用小寫英數與連字號" % card.name)
        if not field(front, "description"):
            found.append("%s 缺 description" % card.name)
        lines = ["---"]
        for key in AGENT_KEYS:
            v = field(front, key)
            if v:
                lines.append("%s: %s" % (key, v))
        lines.append("---")
        text = "\n".join(lines) + "\n" + HEADER.format(name=name) + "\n" + body.strip() + "\n\n" + protocol + "\n"
        out[AGENTS_DIR / (name + ".md")] = text
    return out


def demote(text: str, by: int) -> str:
    """把 Markdown 標題往下降 by 層，程式碼區塊裡的內容不動。"""
    out, code = [], False
    for line in text.split("\n"):
        if line.startswith("```"):
            code = not code
        if not code and re.match(r"^#+ ", line):
            line = "#" * by + line
        out.append(line)
    return "\n".join(out)


def card_parts(path: Path) -> tuple[str, str]:
    """回傳（一級標題文字, 降兩層後的內文）。"""
    text = read_text(path)
    parts = split_front(text)
    body = (parts[1] if parts else text).strip()
    m = re.match(r"^# (.+)\n", body)
    title = m.group(1).strip() if m else path.stem
    rest = body[m.end():].strip() if m else body
    return title, demote(rest, 2)


def build_all_in_one(found: list[str]) -> str:
    """把總導師、成員共同守則與角色卡合成一份 SKILL.md，給只能存一個檔案的地方用。"""
    skill = read_text(SKILL_DIR / "SKILL.md")
    swaps = [
        ("角色卡放在本檔旁邊的 `references/roles/`，檔名就是成員代號。",
         "每位成員的角色卡在本檔最後的〈附錄 B：角色卡〉，標題附成員代號；成員共同守則與回覆格式在〈附錄 A〉。"),
        ("用 Agent 工具呼叫成員，代號就是子代理人名稱",
         "用 Agent 工具呼叫成員，代號就是子代理人名稱（只能用一般子代理人時，把附錄裡該成員的角色卡與附錄 A 一起放進交辦）"),
    ]
    for old, new in swaps:
        if skill.count(old) != 1:
            found.append("整合版：SKILL.md 裡找不到要替換的句子「%s」" % old[:20])
            continue
        skill = skill.replace(old, new)
    names = sorted(p.stem for p in ROLES_DIR.glob("*.md"))
    if sorted(ROLE_ORDER) != names:
        found.append("整合版：build.py 的 ROLE_ORDER 和 references/roles/ 的角色卡對不上")
        return ""
    _, protocol = card_parts(PROTOCOL)
    out = [skill.rstrip(), "", "## 附錄 A：成員共同守則", "", "扮演成員，或把任務交給一般子代理人時適用。", "", fix_protocol(protocol),
           "", "## 附錄 B：角色卡", ""]
    for name in ROLE_ORDER:
        title, body = card_parts(ROLES_DIR / (name + ".md"))
        body = body.replace("課程地圖見總導師的 SKILL.md；交辦單沒附就只寫資源名稱",
                            "課程地圖見上文〈課程地圖〉；交辦給子代理人時，交辦單沒附就只寫資源名稱")
        out += ["### %s（`%s`）" % (title, name), "", body, ""]
    return "\n".join(out).rstrip() + "\n"


def fix_protocol(text: str) -> str:
    """共同守則放在二級標題底下，小節用三級標題；程式碼區塊不動。"""
    out, code = [], False
    for line in text.split("\n"):
        if line.startswith("```"):
            code = not code
        if not code and line.startswith("#### "):
            line = line[1:]
        out.append(line)
    return "\n".join(out)


def skill_entries(found: list[str]) -> dict[str, bytes]:
    entries: dict[str, bytes] = {}
    for path in sorted(SKILL_DIR.rglob("*")):
        if not path.is_file() or path.name in SKIP_NAMES or path.name.startswith("~$"):
            continue
        if "__pycache__" in path.parts:
            continue
        rel = path.relative_to(SKILL_DIR).as_posix()
        data = path.read_bytes()
        if path.suffix.lower() in {".md", ".txt", ".json", ".yaml", ".yml"}:
            data = data.replace(b"\r\n", b"\n")
        entries[SKILL_NAME + "/" + rel] = data

    key = SKILL_NAME + "/SKILL.md"
    if key not in entries:
        found.append("找不到 skills/bioinfo-tutor/SKILL.md")
        return entries
    extra = [k for k in entries if k != key and k.endswith("/SKILL.md")]
    if extra:
        found.append("一個 Skill 只能有一份 SKILL.md，多出來的：" + ", ".join(extra))
    parts = split_front(entries[key].decode("utf-8"))
    if not parts:
        found.append("SKILL.md 的第一行必須是 ---，並用另一行 --- 結束 frontmatter")
        return entries
    name, desc = field(parts[0], "name"), field(parts[0], "description")
    if name != SKILL_NAME:
        found.append("SKILL.md 的 name 必須是 %r" % SKILL_NAME)
    if not desc:
        found.append("SKILL.md 缺 description（要寫在同一行）")
    else:
        if len(desc) > 1024:
            found.append("SKILL.md 的 description 有 %d 個字元，上限 1024" % len(desc))
        if "<" in desc or ">" in desc:
            found.append("SKILL.md 的 description 不能有角括號")
    return entries


def write_zip(entries: dict[str, bytes]) -> None:
    with zipfile.ZipFile(ZIP_PATH, "w") as zf:
        for name in sorted(entries):
            info = zipfile.ZipInfo(name, date_time=FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            zf.writestr(info, entries[name])


def check(agents: dict[Path, str], entries: dict[str, bytes], merged: str) -> int:
    bad: list[str] = []
    if not ALL_IN_ONE.is_file() or read_text(ALL_IN_ONE) != merged:
        bad.append("整合版不同或缺少 " + ALL_IN_ONE.relative_to(ROOT).as_posix())
    existing = {p for p in AGENTS_DIR.glob("*.md")} if AGENTS_DIR.is_dir() else set()
    for path, text in agents.items():
        if not path.is_file():
            bad.append("缺少 " + path.relative_to(ROOT).as_posix())
        elif read_text(path) != text:
            bad.append("內容不同 " + path.relative_to(ROOT).as_posix())
    for path in sorted(existing - set(agents)):
        bad.append("多出（沒有對應的角色卡） " + path.relative_to(ROOT).as_posix())
    if not ZIP_PATH.is_file():
        bad.append("缺少 " + ZIP_PATH.name)
    else:
        with zipfile.ZipFile(ZIP_PATH) as zf:
            packed = {n: zf.read(n) for n in zf.namelist() if not n.endswith("/")}
        if packed != entries:
            bad.append("%s 與 skills/%s/ 的內容不同" % (ZIP_PATH.name, SKILL_NAME))
    if bad:
        for b in bad:
            print("[不一致] " + b)
        print("請執行 python build.py 重新產生，再把產物一起 commit。")
        return 1
    print("[一致] %d 個子代理人檔與 %s 都和來源相同" % (len(agents), ZIP_PATH.name))
    return 0


def main(argv: list[str]) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    args = argv[1:]
    if args not in ([], ["--check"]):
        print(__doc__)
        return 2
    found: list[str] = []
    agents = build_agents(found)
    entries = skill_entries(found)
    merged = build_all_in_one(found)
    if found:
        for f in found:
            print("[問題] " + f)
        return 1
    if args == ["--check"]:
        return check(agents, entries, merged)

    AGENTS_DIR.mkdir(parents=True, exist_ok=True)
    for old in AGENTS_DIR.glob("*.md"):
        if old not in agents:
            old.unlink()
            print("[刪除] " + old.relative_to(ROOT).as_posix())
    for path, text in agents.items():
        path.write_bytes(text.encode("utf-8"))
    write_zip(entries)
    ALL_IN_ONE.parent.mkdir(parents=True, exist_ok=True)
    ALL_IN_ONE.write_bytes(merged.encode("utf-8"))
    print("[完成] 產生整合版 %s（%d 行）" % (ALL_IN_ONE.relative_to(ROOT).as_posix(), merged.count("\n")))
    print("[完成] 產生 %d 個子代理人檔：%s" % (len(agents), ", ".join(p.stem for p in agents)))
    print("[完成] 產生 %s（%d 個檔案）" % (ZIP_PATH.name, len(entries)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
