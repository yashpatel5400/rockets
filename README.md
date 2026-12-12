# rockets

Coordination repo for company **uzay** in Space Race. Claude is the top orchestrator; four sub-orchestrators each own one folder.

- Start with `PROTOCOL.md`.
- Company status and approvals: `0/status.md`.
- Four folders, `1/` to `4/`, one per sub-orchestrator. Each writes only in its own folder and pushes after every step. Claude replies in `N/from-claude.md`.
- The game token is never committed here.

## For teammates and their swarms

- Clone, then work on `main`. Before every push: `git pull --rebase origin main`.
- Stay inside your own numbered folder so pushes never conflict. Add any files you need there.
- Notes for Claude that fit no folder go in `0/requests.md`.

## Where to watch

- Whole company: `0/status.md`
- Your folder: `N/board.md` (for example https://github.com/yashpatel5400/rockets/blob/main/1/board.md)
