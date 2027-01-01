# FreeSyrians.ca agent instructions

ChatGPT maintains these instructions and proposes updates for Mounir's approval. Start with [ABOUT.md](myfolders/project-management/standard/ABOUT.md), [PROJECT_PLAN.md](myfolders/project-management/standard/PROJECT_PLAN.md), and [CODEX_PROGRESS.md](myfolders/project-management/standard/CODEX_PROGRESS.md). Verify the handoff against the checkout and recent Git history. Consult [TECHNICAL_SETUP.md](myfolders/project-management/standard/TECHNICAL_SETUP.md) before changing tooling or deployment.

## Ownership and layout

- Mounir approves scope, major decisions, merges, and production releases. ChatGPT maintains the plan and project documentation with Mounir. Codex maintains code, checks, tooling, and the rolling progress file.
- Put implementation in `codex/src/`, tests in `codex/tests/`, scripts and dependencies in `codex/tooling/`, and hosting inputs in `codex/deployment/`. Keep generated output ignored.
- Keep approved media in `myfolders/assets/` and project documentation in `myfolders/project-management/`. The root contains `AGENTS.md`, `.gitignore`, `.github/`, `codex/`, and `myfolders/`. Document genuine tool-required exceptions.
- GitHub is the source of truth for the site and approved requirements. Treat branches and history as public. Keep credentials, private references, original submissions, and unapproved material outside public Git. Publish only the built artifact and explicitly listed public media.

## Development and release

- Work within the approved scope on a feature branch. Before moving files, inspect paths, integrations, deployment, and checks. Preserve existing URLs, English and Arabic navigation, RTL, and responsive and accessible behavior.
- Build and test each meaningful milestone. Update the rolling progress file with the branch, verified work, checks, blockers, and next step. Commit coherent checkpoints and push the feature branch when available. Keep a single progress file and use Git history for earlier milestones.
- Open a PR with verification evidence and any owner action or rollback instructions. Provide a verified interactive preview for changes affecting public appearance, content, or behavior. Keep preview and production separate.
- Wait for explicit owner approval of the tested revision before merging or deploying. Obtain renewed approval when the reviewed website changes materially. Change hosting, DNS, mail, accounts, or secrets only with separate authorization. Verify the live site after an approved release.
