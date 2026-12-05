# Source

- Repository: https://github.com/vercel-labs/agent-skills (MIT license declared in the README only, no LICENSE file in the repository; text quoted in NOTICE)
- Pinned commit: 5a37a6329fbad3666c3207392a6a7c0110e92efb
- Original path: skills/web-design-guidelines
- Read in full on 2026-12-05 before import (SKILL.md and references/command.md). No script, no execution. The rules are embedded in references/command.md, a snapshot of vercel-labs/web-interface-guidelines at commit 434b7f91364665f2f733b310ec54809bf8f37937; SHA-256 checked equal to the announced one (d246b026...0234). The skill forbids fetching the rules over the network at run time. Only the section "Updating the Guidelines" describes a `gh api` + `curl -o` for a manual update (file downloaded by SHA then reread, nothing is piped to a shell). No prompt injection or invisible Unicode.
- Modifications: tags line added to the frontmatter; NOTICE file added (license quoted from the README); archive skills/web-design-guidelines.zip of the repository not copied (the section "Updating the Guidelines" still points to it).
- Size: SKILL.md 2,092 characters; references/command.md 8,015 characters, read at each review.

Additional modification (2026-12-05, zero emoji rule): green check mark replaced by GOOD, red cross by BAD, rocket by Go, plain check mark by OK in: references/command.md.
