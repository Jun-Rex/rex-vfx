"""合并前检查：每条片子都能单独装、单独用。要有 Node.js 22.20 以上。用法：python3 scripts/check.py"""
import compileall
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
read = lambda path: path.read_text(encoding="utf-8")
folders = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
names = [p.name for p in folders]
problems = []

# 直接问安装工具认得出哪些，不自己猜 SKILL.md 的写法
shown = subprocess.run(["npx", "-y", "skills", "add", str(ROOT), "--list"], capture_output=True, text=True, stdin=subprocess.DEVNULL)
plain = re.sub(r"\x1b\[[0-9;?]*[A-Za-z]", "", shown.stdout)
found = set(re.findall(r"^│ {4}(\S+)\s*$", plain, re.M))
if shown.returncode or not found:
    sys.exit("安装工具没跑起来：\n" + (plain + shown.stderr)[-800:])

home, guide = read(ROOT / "README.md"), read(ROOT / "GUIDE.md")
listed = re.findall(r'<b><a href="skills/([\w-]+)">', home)
if sorted(listed) != names:
    problems.append(f"README.md 里的片子要和 skills/ 一一对应：表里 {sorted(set(listed) ^ set(names))} 对不上")
count = re.search(r"现在有 (\d+) 条", home)
if not count or int(count[1]) != len(names):
    problems.append(f"README.md 开头写的条数要改成 {len(names)}")

for folder in folders:
    name = folder.name
    missing = [f for f in ("SKILL.md", "GUIDE.md", "README.md", "source") if not (folder / f).exists()]
    if not (ROOT / "previews" / f"{name}.webp").is_file():
        missing.append(f"previews/{name}.webp")
    if missing:
        problems.append(f"{name} 缺 {'、'.join(missing)}")
        continue
    skill, page = read(folder / "SKILL.md"), read(folder / "README.md")
    if name not in found:
        problems.append(f"安装命令找不到 {name}：SKILL.md 开头要有 name: {name} 和不为空的 description")
    if read(folder / "GUIDE.md") != guide:
        problems.append(f"skills/{name}/GUIDE.md 和最外面的 GUIDE.md 不一样：改最外面那份，再复制到每条片子里")
    if "## 先问用户" not in skill or "[GUIDE.md](GUIDE.md)" not in skill:
        problems.append(f"{name} 的 SKILL.md 要指到 GUIDE.md，也要有「先问用户」这一节")
    prompt = re.search(r"```text\n(.+?)\n```", page, re.S)
    if not prompt or not prompt[1].startswith(f"下载 https://github.com/Jun-Rex/rex-vfx ，先读 skills/{name}/SKILL.md，"):
        problems.append(f"{name} 的 README.md 里，要复制的那段话开头要写清下载哪个仓库、先读哪个文件")
    if f"npx skills add Jun-Rex/rex-vfx -g --skill {name}\n" not in page:
        problems.append(f"{name} 的 README.md 里安装命令不对")
    for file in folder.rglob("*"):
        if not file.is_file():
            continue
        text = file.read_bytes()
        for wrong in (b"rex-skills", b"RECIPE.md", b"/recipes/"):
            if wrong in text:
                problems.append(f"{file.relative_to(ROOT)} 还写着搬家前的 {wrong.decode()}")
        for other in re.findall(rb"rex-vfx/skills/([\w-]+)", text):
            if other.decode() != name:
                problems.append(f"{file.relative_to(ROOT)} 指到了别的片子 {other.decode()}")
        if file.suffix == ".sh" and (bad := subprocess.run(["bash", "-n", str(file)], capture_output=True, text=True)).returncode:
            problems.append(f"{file.relative_to(ROOT)} 语法不对：{bad.stderr[:200]}")
        if file.suffix in (".mjs", ".cjs") and (bad := subprocess.run(["node", "--check", str(file)], capture_output=True, text=True)).returncode:
            problems.append(f"{file.relative_to(ROOT)} 语法不对：{bad.stderr[:200]}")

# 每一处链接到仓库里的文件都要在
for page in [ROOT / "README.md", ROOT / "GUIDE.md", *(ROOT / "skills").glob("*/*.md")]:
    for link in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)|(?:href|src)=\"([^\"#]+)\"", read(page)):
        target = link[0] or link[1]
        if "://" not in target and not (page.parent / target).exists():
            problems.append(f"{page.relative_to(ROOT)} 里的 {target} 打不开")

if not compileall.compile_dir(str(ROOT / "skills"), quiet=1, force=True):
    problems.append("有 Python 文件语法不对，看上面")
if problems:
    sys.exit("\n".join(problems))
print(f"{len(names)} 条片子都没问题")
