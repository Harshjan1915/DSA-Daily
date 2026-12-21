import argparse
from dataclasses import dataclass
from datetime import datetime
import os
from pathlib import Path
import random
import re
import sys
from typing import Any
from urllib.parse import quote

from bs4 import BeautifulSoup
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

LEETCODE_GRAPHQL_URL = "https://leetcode.com/graphql"
PIED_API_BASE = "https://leetcode-api-pied.vercel.app"
ALFA_API_BASE = "https://alfa-leetcode-api.onrender.com"

BASE_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
    ),
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "en-US,en;q=0.9",
}

SLUG_PATTERN = re.compile(r"https://leetcode\.com/problems/([a-z0-9-]+)/?")
PYTHON_BLOCK_RE = re.compile(
    r"```(?:python3?|py)[^\n]*\n(.*?)```",
    re.IGNORECASE | re.DOTALL,
)


@dataclass
class Problem:
    title: str
    slug: str
    difficulty: str
    content_html: str
    topics: list[str]
    starter_code: str = "# Write your solution here"
    frontend_id: str | None = None
    reference_solution: str | None = None
    solution_source: str | None = None


def build_session() -> requests.Session:
    session = requests.Session()
    session.headers.update(BASE_HEADERS)

    retry = Retry(
        total=3,
        backoff_factor=1.5,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["GET", "POST"],
        raise_on_status=False,
    )
    adapter = HTTPAdapter(max_retries=retry)
    session.mount("https://", adapter)
    session.mount("http://", adapter)

    # Optional: supports authenticated cookies if ever added as GitHub Secrets
    lc_session = os.getenv("LEETCODE_SESSION")
    lc_csrf = os.getenv("LEETCODE_CSRF_TOKEN")
    if lc_session:
        session.cookies.set("LEETCODE_SESSION", lc_session, domain=".leetcode.com")
    if lc_csrf:
        session.cookies.set("csrftoken", lc_csrf, domain=".leetcode.com")
        session.headers["x-csrftoken"] = lc_csrf

    return session


def safe_json(res: requests.Response, source: str) -> Any:
    if not res.ok:
        snippet = res.text[:200].replace("\n", " ")
        raise RuntimeError(f"{source} returned HTTP {res.status_code}: {snippet!r}")
    try:
        return res.json()
    except ValueError as exc:
        snippet = res.text[:200].replace("\n", " ")
        raise RuntimeError(
            f"{source} returned non-JSON (HTTP {res.status_code}): {snippet!r}"
        ) from exc


def load_seen_slugs(output_dir: Path) -> set[str]:
    """Scan existing problem files to avoid repeating questions."""
    seen: set[str] = set()
    if not output_dir.exists():
        return seen
    for md_file in output_dir.glob("*.md"):
        try:
            text = md_file.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        seen.update(SLUG_PATTERN.findall(text))
    return seen


def extract_topics(raw_tags: Any) -> list[str]:
    if not isinstance(raw_tags, list):
        return []
    topics: list[str] = []
    for tag in raw_tags:
        if isinstance(tag, dict) and tag.get("name"):
            topics.append(str(tag["name"]))
        elif isinstance(tag, str) and tag.strip():
            topics.append(tag.strip())
    return topics


def extract_python_snippet(raw_snippets: Any) -> str:
    if not isinstance(raw_snippets, list):
        return "# Write your solution here"
    fallback = None
    for item in raw_snippets:
        if not isinstance(item, dict):
            continue
        lang = (item.get("langSlug") or item.get("lang_slug") or "").lower()
        code = item.get("code")
        if not code:
            continue
        if lang == "python3":
            return code.strip()
        if lang == "python" and fallback is None:
            fallback = code.strip()
    return fallback or "# Write your solution here"


def is_paid_only(item: dict[str, Any]) -> bool:
    return bool(
        item.get("paidOnly")
        or item.get("paid_only")
        or item.get("isPaidOnly")
        or item.get("is_paid_only")
    )


def normalize_problem(raw: dict[str, Any], fallback_slug: str = "") -> Problem | None:
    slug = raw.get("titleSlug") or raw.get("title_slug") or fallback_slug
    title = raw.get("title") or raw.get("questionTitle")
    content = raw.get("content") or raw.get("question")
    if not slug or not title or not content:
        return None

    difficulty = str(raw.get("difficulty") or "Unknown").capitalize()
    frontend_id = raw.get("questionFrontendId") or raw.get("frontend_id") or raw.get("id")
    topics = extract_topics(raw.get("topicTags") or raw.get("topic_tags"))
    starter = extract_python_snippet(raw.get("codeSnippets") or raw.get("code_snippets"))

    return Problem(
        title=str(title),
        slug=str(slug),
        difficulty=difficulty,
        content_html=str(content),
        topics=topics,
        starter_code=starter,
        frontend_id=str(frontend_id) if frontend_id is not None else None,
    )


# ---------------------------------------------------------------------------
# Source 1: LeetCode GraphQL (Primary)
# ---------------------------------------------------------------------------
def graphql_post(session: requests.Session, payload: dict[str, Any]) -> dict[str, Any]:
    headers = {
        "Referer": "https://leetcode.com/problemset/",
        "Origin": "https://leetcode.com",
        "Content-Type": "application/json",
    }
    res = session.post(LEETCODE_GRAPHQL_URL, json=payload, headers=headers, timeout=20)
    data = safe_json(res, "LeetCode GraphQL")
    if not isinstance(data, dict) or data.get("errors"):
        raise RuntimeError(f"GraphQL error payload: {data}")
    return data.get("data") or {}


def fetch_from_leetcode_graphql(
    session: requests.Session,
    seen_slugs: set[str],
    difficulty: str | None = None,
    daily: bool = False,
) -> Problem:
    detail_query = """
    query questionDetail($titleSlug: String!) {
      question(titleSlug: $titleSlug) {
        questionFrontendId
        title
        titleSlug
        difficulty
        content
        topicTags { name slug }
        codeSnippets { langSlug code }
      }
    }
    """

    if daily:
        daily_query = """
        query questionOfToday {
          activeDailyCodingChallengeQuestion {
            question {
              questionFrontendId
              title
              titleSlug
              difficulty
              content
              topicTags { name slug }
              codeSnippets { langSlug code }
            }
          }
        }
        """
        data = graphql_post(session, {"query": daily_query})
        q = (data.get("activeDailyCodingChallengeQuestion") or {}).get("question") or {}
        problem = normalize_problem(q)
        if not problem:
            raise RuntimeError("Daily question missing content.")
        return problem

    list_query = """
    query problemsetQuestionList($categorySlug: String,$limit: Int, $skip: Int,$filters: QuestionListFilterInput) {
      problemsetQuestionList: questionList(
        categorySlug: $categorySlug
        limit: $limit
        skip: $skip
        filters: $filters
      ) {
        total: totalNum
        questions: data {
          title
          titleSlug
          difficulty
          paidOnly
        }
      }
    }
    """
    filters: dict[str, Any] = {}
    if difficulty:
        filters["difficulty"] = difficulty.upper()

    # Step 1: get total count for the active filter
    meta = graphql_post(
        session,
        {
            "query": list_query,
            "variables": {"categorySlug": "", "limit": 1, "skip": 0, "filters": filters},
        },
    )
    total = (meta.get("problemsetQuestionList") or {}).get("total") or 0
    if total <= 0:
        raise RuntimeError("LeetCode returned 0 problems.")

    # Step 2: sample random pages until we find an unseen free problem with content
    page_size = 50
    for _ in range(5):
        max_skip = max(0, total - page_size)
        skip = random.randint(0, max_skip)
        page_data = graphql_post(
            session,
            {
                "query": list_query,
                "variables": {
                    "categorySlug": "",
                    "limit": page_size,
                    "skip": skip,
                    "filters": filters,
                },
            },
        )
        questions = (page_data.get("problemsetQuestionList") or {}).get("questions") or []
        candidates = [
            q
            for q in questions
            if not is_paid_only(q) and q.get("titleSlug") not in seen_slugs
        ]
        random.shuffle(candidates)

        for cand in candidates[:5]:
            slug = cand["titleSlug"]
            detail_data = graphql_post(
                session,
                {"query": detail_query, "variables": {"titleSlug": slug}},
            )
            problem = normalize_problem(detail_data.get("question") or {}, fallback_slug=slug)
            if problem:
                return problem

    raise RuntimeError("Could not find an unseen free problem via GraphQL.")


# ---------------------------------------------------------------------------
# Source 2: leetcode-api-pied.vercel.app (Fallback 1)
# ---------------------------------------------------------------------------
def fetch_from_pied_api(
    session: requests.Session,
    seen_slugs: set[str],
    difficulty: str | None = None,
    daily: bool = False,
) -> Problem:
    if daily:
        res = session.get(f"{PIED_API_BASE}/daily", timeout=20)
        raw = safe_json(res, "Pied API /daily")
        q = raw.get("question", raw) if isinstance(raw, dict) else {}
        problem = normalize_problem(q)
        if problem:
            return problem
        slug = q.get("titleSlug") or q.get("title_slug")
        if slug:
            detail_res = session.get(f"{PIED_API_BASE}/problem/{slug}", timeout=20)
            detail_raw = safe_json(detail_res, "Pied API /problem")
            problem = normalize_problem(detail_raw, fallback_slug=slug)
            if problem:
                return problem
        raise RuntimeError("Pied API /daily did not return complete problem data.")

    if difficulty:
        res = session.get(
            f"{PIED_API_BASE}/problems/filter",
            params={"difficulty": difficulty.capitalize()},
            timeout=20,
        )
    else:
        res = session.get(f"{PIED_API_BASE}/problems", timeout=20)

    payload = safe_json(res, "Pied API /problems")
    items = payload if isinstance(payload, list) else payload.get("problems") or payload.get("data") or []
    candidates = [
        p
        for p in items
        if isinstance(p, dict)
        and not is_paid_only(p)
        and (p.get("title_slug") or p.get("titleSlug")) not in seen_slugs
    ]
    if not candidates:
        raise RuntimeError("No unseen free problems returned by Pied API.")

    random.shuffle(candidates)
    for cand in candidates[:8]:
        slug = cand.get("title_slug") or cand.get("titleSlug")
        if not slug:
            continue
        detail_res = session.get(f"{PIED_API_BASE}/problem/{slug}", timeout=20)
        detail_raw = safe_json(detail_res, f"Pied API /problem/{slug}")
        if isinstance(detail_raw, dict):
            problem = normalize_problem(detail_raw, fallback_slug=slug)
            if problem:
                return problem

    raise RuntimeError("Could not fetch problem detail from Pied API.")


# ---------------------------------------------------------------------------
# Source 3: alfa-leetcode-api.onrender.com (Fallback 2)
# ---------------------------------------------------------------------------
def fetch_from_alfa_api(
    session: requests.Session,
    seen_slugs: set[str],
    difficulty: str | None = None,
    daily: bool = False,
) -> Problem:
    if daily:
        res = session.get(f"{ALFA_API_BASE}/daily", timeout=25)
        raw = safe_json(res, "Alfa API /daily")
        problem = normalize_problem(raw if isinstance(raw, dict) else {})
        if problem:
            return problem
        raise RuntimeError("Alfa API /daily missing content.")

    params: dict[str, Any] = {
        "limit": 50,
        "skip": random.randint(0, 300 if difficulty else 1200),
    }
    if difficulty:
        params["difficulty"] = difficulty.upper()

    res = session.get(f"{ALFA_API_BASE}/problems", params=params, timeout=25)
    raw = safe_json(res, "Alfa API /problems")
    items = raw.get("problemsetQuestionList", []) if isinstance(raw, dict) else []
    candidates = [
        p
        for p in items
        if isinstance(p, dict)
        and not is_paid_only(p)
        and p.get("titleSlug") not in seen_slugs
    ]
    if not candidates:
        raise RuntimeError("No unseen free problems returned by Alfa API.")

    random.shuffle(candidates)
    for cand in candidates[:5]:
        slug = cand["titleSlug"]
        detail_res = session.get(
            f"{ALFA_API_BASE}/select", params={"titleSlug": slug}, timeout=25
        )
        detail_raw = safe_json(detail_res, f"Alfa API /select?titleSlug={slug}")
        if isinstance(detail_raw, dict):
            problem = normalize_problem(detail_raw, fallback_slug=slug)
            if problem:
                return problem

    raise RuntimeError("Could not fetch problem detail from Alfa API.")


def fetch_problem(
    session: requests.Session,
    seen_slugs: set[str],
    difficulty: str | None = None,
    daily: bool = False,
) -> Problem:
    sources = [
        ("LeetCode GraphQL", fetch_from_leetcode_graphql),
        ("LeetCode API Mirror (pied)", fetch_from_pied_api),
        ("Alfa LeetCode API", fetch_from_alfa_api),
    ]
    errors: list[str] = []

    for name, fetcher in sources:
        try:
            print(f"Fetching problem from {name}...")
            return fetcher(session, seen_slugs, difficulty=difficulty, daily=daily)
        except Exception as exc:
            errors.append(f"{name}: {exc}")
            print(f"[WARN] {name} failed: {exc}", file=sys.stderr)

    raise RuntimeError("All sources failed:\n- " + "\n- ".join(errors))


# ---------------------------------------------------------------------------
# Reference Python Solution Fetchers
# ---------------------------------------------------------------------------
def fetch_solution_from_doocs(
    session: requests.Session, problem: Problem
) -> tuple[str, str] | None:
    """Try doocs/leetcode raw GitHub repo (uses padded frontend ID + title)."""
    if not problem.frontend_id or not problem.frontend_id.isdigit():
        return None

    num = int(problem.frontend_id)
    start = (num // 100) * 100
    bucket = f"{start:04d}-{start + 99:04d}"
    folder = quote(f"{num:04d}.{problem.title.strip()}", safe=".")
    path = f"solution/{bucket}/{folder}/Solution.py"
    raw_url = f"https://raw.githubusercontent.com/doocs/leetcode/main/{path}"

    res = session.get(raw_url, timeout=15)
    body = res.text.strip()
    if res.status_code == 200 and body and not body.lower().startswith("<!doctype html"):
        blob_url = f"https://github.com/doocs/leetcode/blob/main/{path}"
        return body, blob_url
    return None


def fetch_solution_from_kamyu104(
    session: requests.Session, problem: Problem
) -> tuple[str, str] | None:
    """Try kamyu104/LeetCode-Solutions raw GitHub repo (uses titleSlug directly)."""
    path = f"Python/{problem.slug}.py"
    raw_url = f"https://raw.githubusercontent.com/kamyu104/LeetCode-Solutions/master/{path}"

    res = session.get(raw_url, timeout=15)
    body = res.text.strip()
    if res.status_code == 200 and body and not body.lower().startswith("<!doctype html"):
        blob_url = f"https://github.com/kamyu104/LeetCode-Solutions/blob/master/{path}"
        return body, blob_url
    return None


def extract_best_python_block(markdown_text: str) -> str | None:
    """Pick the most likely complete Python solution block from a forum post."""
    blocks = [b.strip() for b in PYTHON_BLOCK_RE.findall(markdown_text) if b.strip()]
    if not blocks:
        return None

    full_solutions = [b for b in blocks if "class Solution" in b or "def " in b]
    candidates = full_solutions or blocks
    return max(candidates, key=len)


def fetch_solution_from_leetcode_discuss(
    session: requests.Session, problem: Problem
) -> tuple[str, str] | None:
    """Fallback: top-voted Python 3 community solution via LeetCode GraphQL."""
    list_payload = {
        "query": """
        query ugcArticleSolutionArticles($questionSlug: String!,$orderBy: ArticleOrderByEnum, $tagSlugs: [String!],$first: Int) {
          ugcArticleSolutionArticles(
            questionSlug: $questionSlug
            orderBy: $orderBy
            tagSlugs: $tagSlugs
            first: $first
          ) {
            edges {
              node {
                topicId
                title
                slug
              }
            }
          }
        }
        """,
        "variables": {
            "questionSlug": problem.slug,
            "orderBy": "MOST_VOTES",
            "tagSlugs": ["python3"],
            "first": 3,
        },
    }
    data = graphql_post(session, list_payload)
    edges = (data.get("ugcArticleSolutionArticles") or {}).get("edges") or []

    detail_query = """
    query ugcArticleSolutionArticle($topicId: ID!) {
      ugcArticleSolutionArticle(topicId: $topicId) {
        content
      }
    }
    """
    for edge in edges:
        node = (edge or {}).get("node") or {}
        topic_id = node.get("topicId")
        if not topic_id:
            continue
        detail = graphql_post(
            session,
            {"query": detail_query, "variables": {"topicId": str(topic_id)}},
        )
        content = (detail.get("ugcArticleSolutionArticle") or {}).get("content") or ""
        code = extract_best_python_block(content)
        if code:
            post_slug = node.get("slug") or topic_id
            link = f"https://leetcode.com/problems/{problem.slug}/solutions/{topic_id}/{post_slug}/"
            return code, link

    return None


def fetch_reference_solution(
    session: requests.Session, problem: Problem
) -> tuple[str | None, str | None]:
    """Try each solution source in order; return (None, None) if unavailable."""
    fetchers = [
        ("doocs/leetcode", fetch_solution_from_doocs),
        ("kamyu104/LeetCode-Solutions", fetch_solution_from_kamyu104),
        ("LeetCode Community Solutions", fetch_solution_from_leetcode_discuss),
    ]
    for name, fn in fetchers:
        try:
            result = fn(session, problem)
            if result:
                print(f"Fetched reference Python solution from {name}.")
                return result
        except Exception as exc:
            print(f"[WARN] Solution source {name} failed: {exc}", file=sys.stderr)
    return None, None


# ---------------------------------------------------------------------------
# HTML -> Clean Markdown & File Output
# ---------------------------------------------------------------------------
def html_to_markdown(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")

    # 1. Preserve <pre> blocks as fenced code blocks first
    for pre in soup.find_all("pre"):
        code_block = pre.get_text().strip("\n")
        pre.replace_with(f"\n\n```\n{code_block}\n```\n\n")

    # 2. Inline formatting
    for br in soup.find_all("br"):
        br.replace_with("\n")
    for code in soup.find_all("code"):
        code.replace_with(f"`{code.get_text()}`")
    for strong in soup.find_all(["strong", "b"]):
        text = strong.get_text().strip()
        if text:
            strong.replace_with(f"**{text}**")

    # 3. Structural block spacing
    for li in soup.find_all("li"):
        li.insert_before("- ")
        li.append("\n")
    for block in soup.find_all(["p", "div", "ul", "ol", "h1", "h2", "h3", "h4"]):
        block.append("\n\n")

    text = soup.get_text("").replace("\r\n", "\n")
    lines = [line.rstrip() for line in text.splitlines()]
    cleaned = "\n".join(lines)
    return re.sub(r"\n{3,}", "\n\n", cleaned).strip()


def render_markdown(problem: Problem, date_str: str) -> str:
    heading = (
        f"# {problem.frontend_id}. {problem.title}"
        if problem.frontend_id
        else f"# {problem.title}"
    )
    topics = ", ".join(problem.topics) if problem.topics else "Uncategorized"
    description = html_to_markdown(problem.content_html)

    solution_section = ""
    if problem.reference_solution:
        fence = "````" if "```" in problem.reference_solution else "```"
        source_line = (
            f"\n*Source: [{problem.solution_source}]({problem.solution_source})*\n"
            if problem.solution_source
            else ""
        )
        solution_section = (
            f"\n## Reference Solution (Python)\n\n"
            f"<details>\n"
            f"<summary>Click to reveal solution</summary>\n\n"
            f"{fence}python\n{problem.reference_solution}\n{fence}\n"
            f"{source_line}\n"
            f"</details>\n"
        )

    return (
        f"{heading}\n\n"
        f"- **Date:** {date_str}\n"
        f"- **Difficulty:** {problem.difficulty}\n"
        f"- **Topics:** {topics}\n"
        f"- **Link:** [https://leetcode.com/problems/](https://leetcode.com/problems/){problem.slug}/\n\n"
        f"## Problem Statement\n\n"
        f"{description}\n\n"
        f"## My Solution\n\n"
        f"```python\n{problem.starter_code}\n```\n\n"
        f"## Complexity Analysis\n\n"
        f"- **Time Complexity:** O(?)\n"
        f"- **Space Complexity:** O(?)\n"
        f"{solution_section}"
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Fetch a daily LeetCode DSA problem.")
    parser.add_argument(
        "--difficulty",
        choices=["Easy", "Medium", "Hard"],
        default=None,
        help="Filter random problems by difficulty.",
    )
    parser.add_argument(
        "--daily",
        action="store_true",
        help="Fetch LeetCode's official Daily Coding Challenge instead of a random problem.",
    )
    parser.add_argument(
        "--output-dir",
        default="problems",
        help="Directory where daily Markdown files are saved (default: problems).",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite today's file if it already exists.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    today = datetime.now().strftime("%Y-%m-%d")
    seen_slugs = load_seen_slugs(output_dir)
    session = build_session()
    problem = fetch_problem(
        session,
        seen_slugs=seen_slugs,
        difficulty=args.difficulty,
        daily=args.daily,
    )

    output_file = output_dir / f"{today}-{problem.slug}.md"
    if output_file.exists() and not args.force:
        print(f"{output_file} already exists. Skipping.")
        return 0

    problem.reference_solution, problem.solution_source = fetch_reference_solution(
        session, problem
    )

    markdown = render_markdown(problem, today)
    output_file.write_text(markdown, encoding="utf-8")
    status = "with reference solution" if problem.reference_solution else "without reference solution"
    print(f"Saved [{problem.difficulty}] {problem.title} ({status}) -> {output_file}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
