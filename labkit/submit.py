"""Kiểm tra bài Ngày 2 của nhóm trước khi mở pull request.

Chỉ kiểm hình thức và các quy tắc ghi biên bản (đủ tệp, đã điền, đúng một người ký...).
Đúng tầng, đúng người hay chưa do giảng viên chấm theo ``RUBRIC.md``.
"""
from __future__ import annotations

from datetime import date
import re
from pathlib import Path

#: Tệp bắt buộc, tính từ gốc repo của nhóm.
REQUIRED = (
    "capstone/quyet-dinh/0002-*.md",
    "capstone/quyet-dinh/0003-*.md",
    "ngay-02/lab-hoi-dong.md",
    "capstone/van-hanh/muc-truong-thanh.md",
)

#: Bốn kết quả hợp lệ của một biên bản.
OUTCOMES = ("Chấp thuận", "Chấp thuận có điều kiện", "Trả lại hồ sơ", "Từ chối")

#: Cụm từ không kiểm tra được; gặp thì cảnh báo, không đánh trượt.
VAGUE = (
    "chú ý hơn", "nâng cao nhận thức", "cẩn thận hơn", "theo dõi sát",
    "đảm bảo chất lượng", "khi cần", "phù hợp",
)

#: Tên trường do trang lab xuất ra, quy về tên trường trong ``_mau.md``.
ALIASES = {
    "tầng quyết định": "tầng",
    "người quyết (a)": "a",
    "hỏi ý kiến trước (c)": "c",
    "báo sau (i)": "i",
    "xem lại khi nào": "ngày xem lại",
}

_FIELD = re.compile(r"^\s*[-*]\s*\**([^:*]+?)\**\s*:\s*\**\s*(.*)$")
_PATH = re.compile(r"\]\(([^)]+)\)|\x60([^\x60]+)\x60|(?<!\S)([\w./-]+\.\w+)")


def _fields(text: str) -> dict[str, str]:
    """Đọc các dòng ``- Tên trường: giá trị`` (mẫu repo) hoặc ``**Tên trường:** giá trị`` (trang lab)."""
    out: dict[str, str] = {}
    for line in text.splitlines():
        m = _FIELD.match(line)
        if m:
            key = m.group(1).strip().lower()
            out.setdefault(ALIASES.get(key, key), m.group(2).strip())
    if not out.get("kết quả"):
        # Trang lab ghi kết quả ở đầu dòng "Quyết định: Chấp thuận có điều kiện. …"
        decision = out.get("quyết định", "")
        for outcome in sorted(OUTCOMES, key=len, reverse=True):
            if decision.startswith(outcome):
                out["kết quả"] = outcome
                break
    return out


def _section(text: str, title: str) -> str:
    """Lấy nội dung một mục ``## title`` (tới mục kế tiếp)."""
    m = re.search(rf"^##\s+{re.escape(title)}.*?$(.*?)(?=^##\s|\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def _items(block: str) -> list[str]:
    """Các mục đánh số ``1. …`` đã điền trong một khối."""
    found = re.findall(r"^\s*\d+[.)]\s*(.+)$", block, re.M)
    return [x.strip() for x in found if x.strip() and x.strip() != "…"]


def _conditions(text: str) -> list[str]:
    """Điều kiện: mục ``## Điều kiện`` đánh số (mẫu repo) hoặc gạch đầu dòng sau ``**Điều kiện:**`` (trang lab)."""
    found = _items(_section(text, "Điều kiện"))
    if found:
        return found
    m = re.search(r"^\*\*Điều kiện:\*\*\s*$(.*?)(?=^\*\*[^*\n]+:\*\*|^#|\Z)", text, re.M | re.S)
    bullets = re.findall(r"^\s*[-*]\s+(.+)$", m.group(1), re.M) if m else []
    return [b.strip() for b in bullets if b.strip().lower() not in ("không", "…", "")]


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.strip().lower())


def _valid_review_date(value: str) -> bool:
    """Chấp nhận ngày ISO hoặc ngày/tháng/năm, kiểm tra ngày có thật."""
    if local := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", value):
        day, month, year = map(int, local.groups())
    elif iso := re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", value):
        year, month, day = map(int, iso.groups())
    else:
        return False
    try:
        date(year, month, day)
    except ValueError:
        return False
    return True


def _check_minutes(path: Path, warn: list[str]) -> tuple[bool, str]:
    """Kiểm một biên bản; trả về (đạt, người ký)."""
    text = path.read_text(encoding="utf-8")
    f = _fields(text)
    ok = True

    def bad(msg: str) -> None:
        nonlocal ok
        ok = False
        print(f"  [LỖI] {path.name}: {msg}")

    signer = f.get("a (người ký, một chức danh)", f.get("a", ""))
    for key in ("tầng", "kết quả", "quyết định", "căn cứ pháp lý", "ngày xem lại"):
        if not f.get(key) or f[key] == "…":
            bad(f"chưa điền '{key}'")
    if not signer or signer == "…":
        bad("chưa ghi người ký (A)")
    else:
        if re.search(r"[,;/+&]| và ", signer):
            bad(f"A phải là đúng một chức danh, đang ghi: '{signer}'")
        low = _norm(signer)
        if "hội đồng" in low and "chủ tịch" not in low:
            bad("A là một tập thể ('hội đồng'); A phải là một người, ghi chức danh")
        if re.search(r"\b(de|data engineering)\b", low):
            bad("Data Engineering là custodian, không ký quyết định")
        for role in ("c", "i"):
            others = [_norm(x) for x in re.split(r"[,;]", f.get(role, ""))]
            if low in others:
                bad(f"người ký (A) cũng nằm ở cột {role.upper()}")

    outcome = f.get("kết quả", "")
    if outcome and outcome != "…" and outcome not in OUTCOMES:
        bad(f"'Kết quả' phải là một trong: {', '.join(OUTCOMES)}")
    conds = _conditions(text)
    if outcome == "Chấp thuận có điều kiện" and len(conds) < 2:
        bad("chấp thuận có điều kiện cần ít nhất 2 điều kiện kiểm tra được")
    if outcome in ("Trả lại hồ sơ", "Từ chối") and not conds:
        bad("trả lại hoặc từ chối cần ghi điều kiện mở lại hồ sơ")

    review = f.get("ngày xem lại", "")
    if review and review != "…" and not _valid_review_date(review):
        bad(f"'Ngày xem lại' phải là ngày hợp lệ theo YYYY-MM-DD hoặc D/M/YYYY, đang ghi: '{review}'")

    low_text = text.lower()
    for word in VAGUE:
        if word in low_text:
            warn.append(f"{path.name}: có cụm '{word}': viết lại thành ai làm gì, đo gì, ngưỡng nào")
    return ok, _norm(signer) if signer != "…" else ""


def _rows(text: str) -> list[list[str]]:
    """Các dòng của bảng Markdown đầu tiên có cột 'DE'."""
    table: list[list[str]] = []
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            if table and "DE" in table[0] and "TGĐ" in table[0]:
                break
            table.clear()
            continue
        table.append([cell.strip() for cell in line[1:].removesuffix("|").split("|")])
    if not table or "DE" not in table[0] or "TGĐ" not in table[0]:
        return []
    return [table[0]] + [r for r in table[1:] if not set("".join(r)) <= set("-: ")]


def _check_raci(path: Path) -> bool:
    rows = _rows(path.read_text(encoding="utf-8"))
    if not rows:
        print(f"  [LỖI] {path.name}: không tìm thấy bảng RACI (cần cột TGĐ ... DE)")
        return False
    head, ok, counted = rows[0], True, 0
    de = head.index("DE")
    for r in rows[1:]:
        name = r[0]
        if len(r) != len(head):
            ok = False
            print(f"  [LỖI] RACI '{name}': số cột phải khớp với bảng mẫu")
            continue
        marks = [c.upper() for c in r[1:]]
        if not name or name == "…":
            if any(marks):
                ok = False
                print(f"  [LỖI] {path.name}: có dòng RACI chưa ghi tên quyết định")
            continue
        counted += 1
        if any(mark not in ("", "…", "R", "A", "C", "I") for mark in marks):
            ok = False
            print(f"  [LỖI] RACI '{name}': mỗi ô chỉ dùng R, A, C, I hoặc để trống")
        n_a = marks.count("A")
        if n_a != 1:
            ok = False
            print(f"  [LỖI] RACI '{name}': có {n_a} chữ A, cần đúng 1")
        if r[de].upper() == "A":
            ok = False
            print(f"  [LỖI] RACI '{name}': DE là custodian, không là A")
    if counted < 5:
        ok = False
        print(f"  [LỖI] RACI mới có {counted} quyết định, cần đủ 5")
    return ok


def _has_evidence(proof: str, root: Path) -> bool:
    """Tìm ít nhất một đường dẫn tới tệp có thật trong repo."""
    for match in _PATH.finditer(proof):
        ref = next(part for part in match.groups() if part is not None)
        ref = ref.strip().strip("<>").split("#", 1)[0]
        relative = Path(ref)
        if not ref or relative.is_absolute() or relative.drive or ".." in relative.parts:
            continue
        target = (root / relative).resolve()
        if target.is_relative_to(root) and target.is_file():
            return True
    return False


def _check_maturity(path: Path, root: Path) -> bool:
    ok = True
    dimensions: set[str] = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip()[1:].removesuffix("|").split("|")]
        if len(cells) < 4:
            continue
        dim, score, proof = cells[:3]
        if score == "Điểm (1–5)" or set("".join(cells)) <= set("-: "):
            continue
        dimensions.add(_norm(dim))
        if score == "…":
            continue
        if not re.fullmatch(r"[1-5]", score):
            ok = False
            print(f"  [LỖI] mức trưởng thành '{dim}': điểm phải là số 1–5, đang ghi '{score}'")
        elif int(score) >= 2 and not _has_evidence(proof, root):
            ok = False
            print(f"  [LỖI] mức trưởng thành '{dim}': điểm {score} cần đường dẫn tới một file có thật trong repo")
    if len(dimensions - {""}) != 6:
        ok = False
        print("  [LỖI] bảng mức trưởng thành phải có đủ 6 chiều")
    return ok


def check_submission(root: str | Path = ".") -> bool:
    """Kiểm tra bài Ngày 2 trước khi mở pull request.

    Kiểm: đủ tệp, không còn chỗ ``…`` (bỏ qua dòng trích dẫn ``>``), mỗi biên bản đúng một người ký là một chức danh,
    điều kiện và ngày xem lại, RACI mỗi dòng đúng một A, điểm trưởng thành có bằng chứng.

    Args:
        root: gốc repo của nhóm.

    Returns:
        True nếu sẵn sàng nộp.
    """
    root = Path(root).resolve()
    ok, warn, signers = True, [], []
    files: list[Path] = []
    for pattern in REQUIRED:
        hits = sorted(p for p in root.glob(pattern) if p.is_file() and not p.name.startswith("_"))
        print(f"  [{'OK' if hits else 'THIẾU'}] {pattern}")
        ok &= bool(hits)
        files += hits[:1]

    for p in files:
        lines = p.read_text(encoding="utf-8").splitlines()
        blanks = sum(ln.count("…") for ln in lines if not ln.lstrip().startswith(">"))
        if blanks:
            ok = False
            print(f"  [THIẾU] {p.relative_to(root)} còn {blanks} chỗ '…' chưa điền")

    for p in files:
        if p.parent.name == "quyet-dinh":
            good, signer = _check_minutes(p, warn)
            ok &= good
            signers.append(signer)
        elif p.name == "lab-hoi-dong.md":
            ok &= _check_raci(p)
        elif p.name == "muc-truong-thanh.md":
            ok &= _check_maturity(p, root)

    if len(signers) == 2 and signers[0] and signers[0] == signers[1]:
        warn.append("hai phần cùng một người ký: xem lại hai phần có cùng tầng thật không")
    for w in warn:
        print(f"  [CẢNH BÁO] {w}")
    print("Sẵn sàng nộp" if ok else "Chưa đủ: bổ sung rồi chạy lại")
    return ok


if __name__ == "__main__":
    import sys

    sys.exit(0 if check_submission(sys.argv[1] if len(sys.argv) > 1 else ".") else 1)
