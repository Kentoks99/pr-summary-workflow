# PR Summary Workflow

A Copilot-backed [GitHub Agentic Workflow](https://github.github.com/gh-aw/) that reads a pull request diff and posts a new top-level summary comment. The agent has read-only GitHub tools; a separate safe-output job can post at most one comment to the triggering PR.

## When it runs

- When a PR is opened or its head changes (`synchronize`). Pushing several commits together to one PR is one event, not one event per commit.
- When a new conversation comment or inline review comment is created, or when a review with a nonempty body is submitted. Editing or deleting a comment does not trigger a summary.
- Only human repository collaborators with write access or above can activate the agent. Regular issue comments do not qualify. Fork PR updates and reviews are excluded. A conversation comment on a fork PR can reach the agent because its event does not include the PR head; the agent is instructed to check and skip it.

Eligible runs for the same PR are queued rather than cancelled by newer events. Each run summarizes the PR diff available when it runs, so rapid pushes may yield summaries of the same diff. Comments posted by the workflow use the built-in `GITHUB_TOKEN`, which GitHub does not use to start another run for comment events. The job guard also rejects bot senders.

## Enable Copilot inference

1. Create a [fine-grained personal access token](https://github.com/settings/personal-access-tokens/new?name=COPILOT_GITHUB_TOKEN&user_copilot_requests=read) owned by your user account. Under **Account permissions**, give it **Copilot Requests: Read**. An account with Copilot access is required.
2. Save it as a repository Actions secret named `COPILOT_GITHUB_TOKEN` under **Settings → Secrets and variables → Actions**, or run `gh secret set COPILOT_GITHUB_TOKEN` and enter it at the prompt. Do not put it in source code or use it to publish comments. Standard hosted runners are free on a public repository; inference uses the token owner's Copilot allowance.
3. Open a same-repository test PR. In **Actions**, confirm the run succeeds and posts one new summary. Push another commit and add a conversation comment and an inline comment. Confirm each event produces a separate summary, the bot's comments do not start new runs, and a comment on an ordinary issue does not activate the agent.

## Edit the workflow

The workflow pins `gpt-4.1` to bypass automatic model routing. If Copilot rejects the pin, select a model that supports inference with the token owner's Copilot plan; appearing in the model catalog alone does not guarantee inference access.

The GitHub tool can read unmerged PR diffs only within `kentoks99/pr-summary-workflow`. If you copy this workflow to another repository, update `tools.github.allowed-repos` to that repository's lowercase `owner/name`.

Edit [the Markdown definition](.github/workflows/pr-summary.md), then regenerate the lock file:

```sh
gh extension install github/gh-aw --pin v1.4.8
gh aw compile pr-summary --strict
```

Commit both the definition and [generated workflow](.github/workflows/pr-summary.lock.yml), along with any changes to the generated action pins. GitHub Actions runs the generated workflow, not the Markdown file.
