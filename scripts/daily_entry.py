#!/usr/bin/env python3
"""Adds one short dated entry to entries/ for today (Asia/Kolkata).

Run by the daily GitHub Actions workflow. If today's entry already exists,
nothing is written, so the workflow stays idempotent.
"""
from datetime import datetime, timezone, timedelta
from pathlib import Path

IST = timezone(timedelta(hours=5, minutes=30))
START = datetime(2026, 12, 22, tzinfo=IST).date()

TIPS = [
    ("git switch -c creates and checks out a branch",
     "`git switch -c <branch>` does both steps in one command and is the modern replacement for `git checkout -b`."),
    ("Undo the last commit but keep the changes",
     "`git reset --soft HEAD~1` moves the branch back while leaving your changes staged."),
    ("See what a commit changed without the full diff",
     "`git show --stat <sha>` lists files and line counts; `git show <sha> -- path` narrows it to one file."),
    ("Find the commit that introduced a bug",
     "`git bisect start`, mark a good and bad commit, then let Git binary-search history for you."),
    ("Search code history with pickaxe",
     "`git log -S \"someString\"` finds commits that added or removed a string."),
    ("List only staged or unstaged files",
     "`git diff --name-only` for unstaged work, `git diff --cached --name-only` for staged files."),
    ("Fix the message of the last commit",
     "`git commit --amend -m \"new message\"` rewrites it; avoid amending commits you already pushed to shared branches."),
    ("See branches already merged or not merged",
     "`git branch --merged` and `git branch --no-merged` help with cleanup."),
    ("Keep untracked files during stash",
     "`git stash push -u` includes untracked files; restore with `git stash pop`."),
    ("Who owns a file on Linux",
     "`stat -c '%U %G %a %n' file` prints owner, group, and permissions in one line."),
    ("Find large files fast on Linux",
     "`du -ah . | sort -rh | head -20` sorts by size, largest first."),
    ("Follow a running log file",
     "`tail -f /var/log/syslog` streams new lines as they arrive."),
    ("Search for a string in a directory tree",
     "`grep -rn \"pattern\" .` works everywhere; `rg \"pattern\"` is much faster when installed."),
    ("Get a listening port's process",
     "`ss -ltnp` shows TCP listeners and the owning process."),
    ("Find SUID binaries",
     "`find / -perm -4000 -type f 2>/dev/null` lists them; useful in privilege-escalation practice."),
    ("Quick file-transfer server",
     "`python3 -m http.server 8000 --bind 127.0.0.1` serves the current directory locally."),
    ("Count lines in a command's output",
     "Pipe to `wc -l`, for example `git log --oneline | wc -l`."),
    ("Reverse DNS quick check",
     "`dig -x <ip> +short` asks the PTR record for an address."),
    ("curl with headers and body",
     "`curl -i` shows response headers; `curl -d 'a=1'` sends form data."),
    ("Check a JWT without validating it",
     "Split the token on `.`, base64url-decode the payload and inspect scopes and expiry for debugging."),
    ("Password hashing: use bcrypt, scrypt or argon2",
     "They are deliberately slow. Never use plain SHA-256 for passwords."),
    ("Never commit .env files",
     "Add `.env` and `.env.*` to `.gitignore` and commit `.env.example` only."),
    ("CSP as defense in depth",
     "A strict `Content-Security-Policy` limits script sources; start with `default-src 'self'` and loosen only what breaks."),
    ("Security headers worth adding",
     "`Strict-Transport-Security`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, and `Permissions-Policy`."),
    ("npm audit both locally and in CI",
     "`npm audit --omit=dev` focuses on production dependencies."),
    ("Keep dependencies locked",
     "Commit `package-lock.json` and use `npm ci` in CI for reproducible installs."),
    ("TypeScript: satisfies checks without widening",
     "`const config = {...} satisfies Config` validates the shape while keeping literal types."),
    ("as const makes literals readonly and narrow",
     "Handy for tuples and enum-like objects."),
    ("Object.fromEntries is the inverse of Object.entries",
     "Quickly rebuild objects after mapping entries."),
    ("Array at(-1) reads the last item",
     "`arr.at(-1)` works on arrays and strings, no `length - 1` needed."),
    ("Optional chaining with call",
     "`fn?.()` calls only if defined; `obj?.prop` short-circuits cleanly."),
    ("structuredClone is the built-in deep copy",
     "No JSON round-trip needed for plain data."),
    ("React: keys must be stable",
     "Never use the array index as key when list order can change."),
    ("useMemo is not free",
     "Only memoize expensive computations or referential-stability needs."),
    ("Next.js server vs client components",
     "Components are server components by default; add \"use client\" only where hooks or browser APIs are needed."),
    ("Next.js route handlers live in app/api",
     "A `route.ts` exporting `GET`/`POST` acts as an API endpoint."),
    ("force-dynamic opts a page out of static caching",
     "Useful for pages that read live data on each request."),
    ("Postgres: explain before optimizing",
     "Run `EXPLAIN ANALYZE` on slow queries to see the actual plan."),
    ("Index columns used in WHERE and JOIN",
     "And keep an eye on unused indexes, which slow down writes."),
    ("SQL injection stops with parameterized queries",
     "Never interpolate user input into SQL strings."),
    ("Docker: copy package files before source",
     "Copying `package*.json` first lets dependency layers stay cached."),
    ("Docker multi-stage builds shrink images",
     "Build in one stage, copy only the runtime artifacts into the final stage."),
    ("Docker: run as a non-root user",
     "Add `USER app` after creating a user to reduce container impact."),
    ("GitHub Actions: cache npm dependencies",
     "`actions/setup-node` with `cache: npm` speeds up repeat runs."),
    ("GitHub Actions: least-privilege tokens",
     "Set top-level `permissions: contents: read` and elevate per job only when needed."),
    ("AWS S3: block public access by default",
     "Only open buckets intentionally, and prefer presigned URLs for sharing."),
    ("IAM roles beat long-lived keys",
     "Attach roles to instances or CI via OIDC instead of storing access keys."),
    ("CloudFormation drift detection",
     "Use drift detection to spot resources changed outside the stack."),
    ("Terraform: always run plan before apply",
     "And commit `.terraform.lock.hcl` for provider version pinning."),
    ("Python: pathlib over string paths",
     "`Path(\"a\") / \"b\"` is portable and readable."),
    ("Python: use with for files and connections",
     "Context managers guarantee cleanup even on exceptions."),
    ("Python virtual environments keep deps isolated",
     "`python -m venv .venv` then activate before installing."),
    ("curl -sS hides progress but keeps errors",
     "Handy in scripts and CI."),
    ("Stdin, stdout, stderr: redirect properly",
     "`cmd > out 2> err` separates streams; `2>&1` merges them."),
    ("Use set -euo pipefail in bash scripts",
     "Fail on errors, undefined variables, and failed pipes."),
    ("Base64 is encoding, not encryption",
     "Never use it to protect secrets."),
    ("Enumeration order matters in labs",
     "Ports, services, versions, then web content, before trying to exploit anything."),
    ("Keep a lab journal",
     "Note every finding and dead end; it makes reports and write-ups far easier."),
]


def main() -> None:
    now = datetime.now(IST)
    day = now.strftime("%Y-%m-%d")
    root = Path(__file__).resolve().parent.parent
    out_dir = root / "entries"
    out_dir.mkdir(exist_ok=True)
    target = out_dir / f"{day}.md"
    if target.exists():
        print(f"Entry already exists for {day}")
        return
    idx = (now.date() - START).days % len(TIPS)
    title, body = TIPS[idx]
    styles = [
        f"# {day}\n\n**{title}**\n\n{body}\n",
        f"# {day}\n\n## {title}\n\n{body}\n",
        f"# {day}\n\n- **{title}**\n\n{body}\n",
    ]
    target.write_text(styles[idx % len(styles)], encoding="utf-8")
    print(f"Wrote {target}")


if __name__ == "__main__":
    main()
