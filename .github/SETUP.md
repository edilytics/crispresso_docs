# Docs auto-update: setup & verification

Automatic PR generation when CRISPResso2 releases a new version.
Design: `.pi/plans/master-design-*.md`. Implementation order & risks are in
its "Engineering Review" section.

## How it works (short version)

- `detect.yml` runs weekly (Mon 08:17 UTC) and on `workflow_dispatch` /
  `repository_dispatch`. If the latest `pinellolab/CRISPResso2` release isn't
  documented yet, it runs `scripts/add_version.py`, pushes a `docs-bot/<tag>`
  branch, and opens a PR.
- `preview.yml` runs on every PR: builds the site with `build_all.sh` and
  deploys a preview to GitHub Pages at
  `https://<owner>.github.io/<repo>/pr-preview/pr-<number>/`.
- A human reviews the preview and merges. AWS Amplify then builds production.

## One-time repository setup

1. **GitHub Pages source = branch.**
   Settings → Pages → "Build and deployment" → Source = **Deploy from a
   branch**; branch = `gh-pages` / root. Create the branch by merging the first
   preview (pr-preview-action creates it automatically), or push an empty one.
   > ⚠️ Do **not** choose "GitHub Actions" — pr-preview-action does not work
   > with that source (per its README).

2. **Workflow write permissions.**
   Settings → Actions → General → "Workflow permissions" →
   **Read and write permissions** (so pr-preview-action can push to `gh-pages`).

3. Both workflows already declare the `permissions:` they need
   (`contents: write`, `pull-requests: write`).

No other secrets are required for the cron path. The default `GITHUB_TOKEN`
covers reading the public `pinellolab` release API, pushing the branch, opening
the PR, and pushing previews.

## Verifying it works

You can't fully test the success path without a real new release, but:

- **Heartbeat / no-op:** Actions → `docs-bot-detect` → Run workflow (no tag).
  It resolves `v2.3.4` (latest), sees it's already documented, and exits green.
  A green weekly run is your "system is alive" signal.
- **Idempotency:** Run `docs-bot-detect` with an existing tag (e.g. `v2.3.4`).
  It skips ("already documented") without opening a PR.
- **First real release PR:** click the preview link, then check:
  - The new version appears in the **left sidebar** and the **version
    dropdown** (top-right).
  - Internal links/assets resolve under the `/pr-preview/pr-<n>/` subpath.
  - Parameters / changelog pages render for the new version.
- **Merge → Amplify** rebuilds production; confirm the new version is live.

## Failure handling (premise 6)

If generation fails (most commonly: the changelog header for the release isn't
published yet — see below), `scripts/add_version.py` writes `BOT_ERROR.txt`,
the PR is still opened (title prefixed `[NEEDS FIX]`), and `preview.yml` fails
**red** with the error shown. Fix the upstream cause and re-run
`docs-bot-detect` with the tag (it pushes to the same `docs-bot/<tag>` branch).

## ⚠️ Changelog source — known deviation from the original plan

The plan said "fetch the changelog from the release tag." Verification proved
that wrong:
- `pinellolab/CRISPResso2/<tag>/CHANGELOG.md` **404s on older tags**.
- The `v2.3.4` tag's changelog lumps its entries under `## Unreleased`.
- `pinellolab/master/CHANGELOG.md` has **no `## v2.3.4` header**.

The only source with proper per-version headers is
**`edilytics/CRISPResso2/master/CHANGELOG.md`** (set as `CHANGELOG_URL` in
`generate.py`). **Operational consequence:** when `pinellolab` releases a new
version, someone must add the `## vX.Y.Z - Name - Date` header to the edilytics
fork's changelog before the bot can generate that version's docs. If they
don't, generation fails → red CI (premise 6). This is a pre-existing manual
dependency the automation preserves, not introduces.

## Optional accelerator (Phase 4 — upstream cooperation)

The cron above is fully functional on its own. To get near-real-time PRs
instead of waiting up to a week, add an `on: release` workflow **upstream** in
`pinellolab/CRISPResso2` that fires `repository_dispatch` into this repo:

```yaml
# .github/workflows/notify-docs.yml  (in pinellolab/CRISPResso2)
on:
  release:
    types: [published]
jobs:
  notify:
    runs-on: ubuntu-latest
    steps:
      - run: |
          curl -fsSL -X POST \
            -H "Accept: application/vnd.github+json" \
            -H "Authorization: Bearer ${{ secrets.DOCS_DISPATCH_PAT }}" \
            https://api.github.com/repos/edilytics/crispresso_docs/dispatches \
            -d '{"event_type":"crispresso-release","client_payload":{"tag":"${{ github.event.release.tag_name }}","name":"${{ github.event.release.name }}","html_url":"${{ github.event.release.html_url }}"}}'
```

`DOCS_DISPATCH_PAT` is a fine-grained PAT (owned by edilytics, scoped to
`edilytics/crispresso_docs` with `contents: write` + `actions: write`) stored
as a secret **in pinellab's repo**. `detect.yml` already accepts
`repository_dispatch` (`crispresso-release`), so no changes are needed here.
edilytics owns PAT rotation; if it expires, the cron safety net still opens the
PR within a week.
