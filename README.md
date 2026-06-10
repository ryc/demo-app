# demo-app

Minimal Python CI/CD demo: GitHub Actions builds, tests, and deploys a static
page to GitHub Pages.

## Pipeline

`uv sync → ruff check → pytest → build.py → deploy to Pages` (deploy runs on
`main` only; PRs run everything except deploy).

## Run locally

```bash
uv sync
uv run ruff check .
uv run pytest -q
uv run python build.py   # writes dist/index.html
```

Open `dist/index.html` in a browser to inspect the built output.

## Inspect the pipeline

Push to a branch / open a PR and watch the **Actions** tab. On merge to `main`,
the **deploy** job publishes to Pages (URL shown in the job's environment).
One-time setup: repo **Settings → Pages → Source: GitHub Actions**.

## Teardown / destroy

No cloud infrastructure is provisioned, so teardown is just undoing GitHub state:

- **Stop deploys:** disable the workflow (Actions tab → ci-cd → Disable), or
  delete `.github/workflows/ci-cd.yml`.
- **Remove the live site:** Settings → Pages → set Source to **None** (or delete
  the `github-pages` environment under Settings → Environments).
- **Clear artifacts/runs:** delete the `github-pages` artifact and old runs from
  the Actions tab if you want a clean slate.
- **Full cleanup:** delete the repository.

## Assumptions & shortcuts

- "Deploy target" is GitHub Pages instead of AWS, so the pipeline is fully
  self-contained (no cloud creds/billing) for review.
- Single static artifact stands in for the real React+Python app.
- No staging environment, image scanning, or manual approval gate.
- Tests are illustrative unit tests, not full coverage.

## Next steps with more time

- Deploy to ECS Fargate (build/push image to ECR, rolling/canary via CodeDeploy).
- Add staging env + integration tests + manual approval before prod.
- Add image vuln scanning and dependency caching.
- Wire in OTel-based logs/metrics/traces and deploy-on-green to real infra.
