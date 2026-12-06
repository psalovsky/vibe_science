# Vibe Science on X — publishing setup

Status: workflow and launch copy prepared; no connected X account or live delivery verified.

Display name: Vibe Science. Suggested username: @VibeScience (availability not verified); alternatives @VibeScienceLab, @VibeSciOpen. Bio: Open science for curious minds. AI-assisted research, bold hypotheses, reproducible experiments. Curiosity is the starting point. Evidence is the deciding factor.

## One-time setup (owner)
1. Register the dedicated X account at https://x.com/i/flow/signup and verify it. Set the profile name, bio, and website (https://psalovsky.github.io/vibe_science/ when live, otherwise the repository URL). Configure any required automation disclosure and human-managed account association: https://help.x.com/en/using-x/automated-account-labels .
2. Create/sign into https://buffer.com/ and connect **only the intended Vibe Science X channel**. Configure a posting schedule (e.g. one or two slots/day). Review applicable plan/queue/API limits and the X automation rules: https://help.x.com/en/rules-and-policies/x-automation .
3. Create a Buffer API key with permission to create posts: https://support.buffer.com/en-us/articles/how-to-create-your-buffer-api-key-ShIgYVwM6j . Obtain the dedicated X channel ID via Buffer's API explorer (https://developers.buffer.com/) or channel list. Verify its platform and handle before proceeding.
4. In repository Settings → Secrets and variables → Actions, create repository secret BUFFER_API_KEY and repository variable BUFFER_X_CHANNEL_ID. Never commit or paste the API key into chat. Set repository variable X_AUTOPUBLISH_ENABLED to true only after verification and owner approval. Leave it unset/false to disable sending.
5. In Actions → Queue Vibe Science posts on X → Run workflow (main), select issue_number 0 (intro) and dry_run true. Inspect preview. Once ready, run with dry_run false; verify Buffer queue and eventual X publication. Queue initial issues 1–7 using one manual run per issue, keeping posting frequency within the channel's limits. The launch text is in social/x-launch-posts.json. Do not separately post the same text manually and via the workflow.

## Automatic mode
New issues authored by psalovsky queue once on creation; external contributions queue only when the owner adds the share-on-x label. Create the label in GitHub if using that path. Titles are rendered as neutral research discussion announcements (no invented scientific conclusion), and curated launch texts are used for existing topics. No automatic mentions, replies, follows or re-posting on edits. Only the canonical public Vibe Science repository is used. Automation does not use or disclose private research repositories.

The workflow records a GitHub bot receipt on the issue before contacting Buffer (intro uses issue #6). Buffer's successful response updates the receipt; inspect Buffer for actual delivery. A pending receipt after an interruption is deliberately not auto-retried. Check queue and sent history before removing a pending bot receipt and manually retrying; never remove a successful receipt. If posting manually, do not also enqueue via this workflow. Buffer API limits or rejected posts require reconciliation. No credentials in logs.

GitHub Actions uses the default branch and triggers on issues opened or owner label approval. Public issue authors cannot access secrets or auto-queue unapproved content. Buffer handles posting time and X OAuth. See https://developers.buffer.com/guides/posts-and-scheduling.html . Free plan limits apply; no paid services are ordered by adding this code.

## Status
Code must be verified with a dry run and one live post after connecting the account. No claim of an active X channel, queue or successful publication until confirmed.
