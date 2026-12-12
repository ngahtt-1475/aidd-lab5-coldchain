#!/usr/bin/env python3
"""Tạo toàn bộ backlog LAB-5 lên GitHub: label → issue → sub-issue → Project (public) → field → giá trị.
Chạy trong GitHub Codespaces (hoặc máy có gh CLI đã đăng nhập với scope `project`):
    python3 tools/setup_github.py
Chạy lại được nhiều lần: issue/field/item đã có thì dùng lại, không tạo trùng.
"""
import json, subprocess, sys, time, re, os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = json.load(open(os.path.join(HERE, "backlog.json"), encoding="utf-8"))
PROJECT_TITLE = DATA["project_title"]
STATUS = ["Todo", "In Progress", "In Review", "Blocked", "Done"]
STATUS_COLOR = {"Todo": "GRAY", "In Progress": "YELLOW", "In Review": "PURPLE", "Blocked": "RED", "Done": "GREEN"}


def sh(args, check=True, quiet=False):
    p = subprocess.run(args, capture_output=True, text=True)
    if check and p.returncode != 0:
        if not quiet:
            print("  ! lệnh lỗi:", " ".join(a if len(a) < 80 else a[:77] + "..." for a in args))
            print("   ", (p.stderr or p.stdout).strip()[:400])
        raise RuntimeError(p.stderr or p.stdout)
    return p.stdout


def gql(query, **vars):
    args = ["gh", "api", "graphql", "-H", "GraphQL-Features: sub_issues", "-f", f"query={query}"]
    for k, v in vars.items():
        args += (["-F", f"{k}={v}"] if isinstance(v, int) else ["-f", f"{k}={v}"])
    return json.loads(sh(args))


def step(msg):
    print("\n== " + msg, flush=True)


# ---------------------------------------------------------------- 0. kiểm tra
step("0. Kiểm tra đăng nhập và repo")
if os.environ.get("CODESPACES") and os.environ.get("GITHUB_TOKEN"):
    sys.exit("Token mặc định của Codespaces không tạo được Project. Chạy lệnh sau rồi chạy lại script:\n"
             "  unset GITHUB_TOKEN && gh auth login -h github.com -p https -s project -w")
try:
    repo = json.loads(sh(["gh", "repo", "view", "--json", "nameWithOwner,visibility,url,owner"]))
except RuntimeError:
    sys.exit("Không đọc được repo. Hãy chạy lệnh này bên trong thư mục repo (Codespaces).")
REPO, OWNER = repo["nameWithOwner"], repo["owner"]["login"]
print("  repo:", REPO, "| visibility:", repo["visibility"])
if repo["visibility"] != "PUBLIC":
    print("  ! Repo chưa public. Đề bài yêu cầu public: Settings → General → Danger Zone → Change visibility.")
scopes = sh(["gh", "api", "-i", "user"]).lower()
m = re.search(r"x-oauth-scopes:([^\n]*)", scopes)
if m and "project" not in m.group(1):
    sys.exit("Thiếu quyền 'project'. Chạy:  unset GITHUB_TOKEN && gh auth login -h github.com -p https -s project -w   rồi chạy lại script.")

# ---------------------------------------------------------------- 1. label
step("1. Tạo label")
for name, color, desc in DATA["labels"]:
    sh(["gh", "label", "create", name, "--color", color, "--description", desc, "--force"])
    print("  label:", name)

# ---------------------------------------------------------------- 2. issue
step("2. Tạo issue (epic → issue → sub-issue)")
existing = {i["title"]: i for i in json.loads(sh(["gh", "issue", "list", "--state", "all", "--limit", "500", "--json", "number,title,id,url"]))}
ALL = DATA["epics"] + DATA["items"]
mismatch = 0
for it in ALL:
    if it["title"] in existing:
        e = existing[it["title"]]
        it.update(gh_number=e["number"], node_id=e["id"], url=e["url"])
    else:
        args = ["gh", "api", f"repos/{REPO}/issues", "-f", f"title={it['title']}", "-f", f"body={it['body']}"]
        for lb in it["labels"]:
            args += ["-f", f"labels[]={lb}"]
        r = json.loads(sh(args))
        it.update(gh_number=r["number"], node_id=r["node_id"], url=r["html_url"])
        time.sleep(0.8)  # tránh giới hạn tạo nội dung
    if it["gh_number"] != it["number"]:
        mismatch += 1
    print(f"  #{it['gh_number']:<3} {it['title'][:70]}")
if mismatch:
    print(f"  ! {mismatch} issue có số khác dự kiến (repo đã có issue/PR trước đó). Số trong các file .md sẽ lệch — báo lại để sửa.")

step("3. Gắn sub-issue")
by_key = {it["key"]: it for it in ALL}
for it in DATA["items"]:
    parent = by_key[it["parent"]]
    try:
        gql("mutation($p:ID!,$c:ID!){addSubIssue(input:{issueId:$p,subIssueId:$c}){issue{number}}}", p=parent["node_id"], c=it["node_id"])
        print(f"  #{parent['gh_number']} ⊃ #{it['gh_number']}")
    except RuntimeError as e:
        if "already" in str(e).lower() or "duplicate" in str(e).lower():
            print(f"  #{parent['gh_number']} ⊃ #{it['gh_number']} (đã có)")
        else:
            raise

# ---------------------------------------------------------------- 3. project
step("4. Tạo GitHub Project (public) và liên kết repo")
projects = json.loads(sh(["gh", "project", "list", "--owner", OWNER, "--format", "json", "--limit", "100"]))["projects"]
proj = next((p for p in projects if p["title"] == PROJECT_TITLE), None)
if not proj:
    proj = json.loads(sh(["gh", "project", "create", "--owner", OWNER, "--title", PROJECT_TITLE, "--format", "json"]))
PN, PID, PURL = str(proj["number"]), proj["id"], proj["url"]
sh(["gh", "project", "edit", PN, "--owner", OWNER, "--visibility", "PUBLIC", "--description", DATA["project_desc"], "--readme", DATA["project_readme"]])
sh(["gh", "project", "link", PN, "--owner", OWNER, "--repo", REPO], check=False)
print("  Project:", PURL)


def fields():
    return {f["name"]: f for f in json.loads(sh(["gh", "project", "field-list", PN, "--owner", OWNER, "--format", "json", "--limit", "50"]))["fields"]}


step("5. Tạo field")
F = fields()
for name, kind, opts in DATA["fields"]:
    if name in F:
        continue
    args = ["gh", "project", "field-create", PN, "--owner", OWNER, "--name", name, "--data-type", kind]
    if opts:
        args += ["--single-select-options", ",".join(opts)]
    sh(args)
    print("  field:", name)

# Status: thêm In Review, Blocked
F = fields()
st = F["Status"]
have = [o["name"] for o in st.get("options", [])]
if have != STATUS:
    try:
        opts = ",".join('{name:"%s",color:%s,description:""}' % (s, STATUS_COLOR[s]) for s in STATUS)
        gql("mutation($f:ID!){updateProjectV2Field(input:{fieldId:$f,singleSelectOptions:[%s]}){projectV2Field{... on ProjectV2SingleSelectField{name}}}}" % opts, f=st["id"])
        print("  Status:", " / ".join(STATUS))
    except RuntimeError:
        print("  ! Không đổi được cột Status bằng API → In Review/Blocked sẽ ghi vào field 'Trạng thái chi tiết'.")

# Iteration
if "Iteration" not in F:
    its = ",".join('{title:"%s",startDate:"%s",duration:14}' % (t, d) for t, d in DATA["sprints"])
    try:
        gql("mutation($p:ID!){createProjectV2Field(input:{projectId:$p,dataType:ITERATION,name:\"Iteration\",iterationConfiguration:{startDate:\"%s\",duration:14,iterations:[%s]}}){projectV2Field{... on ProjectV2IterationField{id}}}}" % (DATA["sprints"][0][1], its), p=PID)
        print("  field: Iteration (", len(DATA["sprints"]), "sprint )")
    except RuntimeError:
        print("\n  ! API không tạo được field Iteration. Làm tay 1 lần rồi chạy lại script:")
        print("    Project → ⚙ Settings → + New field → tên 'Iteration' → kiểu Iteration → Start 2026-11-30, 2 weeks → Save")
        sys.exit(1)

F = fields()
it_q = gql("""query($p:ID!){node(id:$p){... on ProjectV2{fields(first:50){nodes{... on ProjectV2IterationField{name id configuration{
  iterations{id title} completedIterations{id title}}}}}}}}""", p=PID)
ITER = {}
for n in it_q["data"]["node"]["fields"]["nodes"]:
    if n and n.get("name") == "Iteration":
        ITER_FIELD = n["id"]
        for x in n["configuration"]["iterations"] + n["configuration"]["completedIterations"]:
            ITER[x["title"]] = x["id"]


def opt(field, name):
    for o in F[field]["options"]:
        if o["name"] == name:
            return o["id"]
    return None


# ---------------------------------------------------------------- 4. item + giá trị
step("6. Thêm issue vào Project và điền field (mất vài phút)")
for it in ALL:
    item = json.loads(sh(["gh", "project", "item-add", PN, "--owner", OWNER, "--url", it["url"], "--format", "json"]))
    iid = item["id"]
    base = ["gh", "project", "item-edit", "--id", iid, "--project-id", PID]
    sh(base + ["--field-id", F["SWP (đã review)"]["id"], "--number", str(it["swp"])])
    sh(base + ["--field-id", F["Giờ ước lượng"]["id"], "--number", str(it["hours"])])
    for fname, val in (("Phụ trách (giả định)", it["who"]), ("Loại", it["kind"]), ("Ràng buộc đặc thù", it["constraint"]), ("Epic", it["epic_name"])):
        o = opt(fname, val)
        if o:
            sh(base + ["--field-id", F[fname]["id"], "--single-select-option-id", o])
    status = it["status"]
    o = opt("Status", status) or opt("Status", {"In Review": "In Progress", "Blocked": "Todo"}.get(status, status))
    if o:
        sh(base + ["--field-id", F["Status"]["id"], "--single-select-option-id", o])
    if it.get("sprint_name") and it["sprint_name"] in ITER:
        sh(base + ["--field-id", ITER_FIELD, "--iteration-id", ITER[it["sprint_name"]]])
    print(f"  #{it['gh_number']:<3} SWP={it['swp']:<3} {it['hours']:>4}h  {status:<11} {it.get('sprint_name') or ''}")

step("7. Đóng các issue đã Done")
for it in ALL:
    if it["status"] == "Done":
        sh(["gh", "issue", "close", str(it["gh_number"]), "--reason", "completed"], check=False)

# ---------------------------------------------------------------- 5. ghi link Project vào tài liệu
step("8. Ghi link Project vào README.md / progress-report.md và đẩy lên repo")
root = os.path.dirname(HERE)
changed = False
for fn in ("README.md", "PREMISE.md", "progress-report.md", "estimate.md", "task-breakdown.md", "AI-report.md"):
    p = os.path.join(root, fn)
    if os.path.exists(p):
        s = open(p, encoding="utf-8").read()
        if "{{PROJECT_URL}}" in s or "{{REPO_URL}}" in s:
            s = s.replace("{{PROJECT_URL}}", PURL).replace("{{REPO_URL}}", repo["url"])
            open(p, "w", encoding="utf-8").write(s); changed = True
if changed:
    sh(["git", "-C", root, "add", "-A"])
    sh(["git", "-C", root, "commit", "-m", "docs: thêm link GitHub Project"], check=False)
    sh(["git", "-C", root, "push"], check=False)

print("\nXONG.")
print("Repo   :", repo["url"])
print("Project:", PURL)
print("Bước cuối (làm tay, 1 phút): mở Project → New view → Board → Group by Status; thêm view Table nhóm theo Iteration.")
