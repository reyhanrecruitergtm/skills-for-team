# RecruiterGTM — Skills for Team

The current, **safe** slice of Reyhan's Claude Code toolkit — Content, Outbound, Research and Sourcing, plus shared building blocks. Auto-refreshed every time Reyhan's workspace is updated.

**Excluded by design:** finance (finance-ops, invoicing, payslips), personal (mortgage, immigration, car), internal product (pulse-*), maintenance (skill-audit), and client-private content instances. Never contains `.env` or keys.

## Install
```bash
git clone git@github.com:reyhanrecruitergtm/skills-for-team.git
cd skills-for-team
cp .env.example .env      # add your own keys
claude                    # skills auto-load from .claude/
```
Or copy `.claude/skills/*` + `.claude/agents/*` into your own `~/.claude/`.

## What's inside (62 skills)
- affiliate-tracker
- agreement-generator
- animate
- animation-vocabulary
- apple-design
- april-weekly-leads
- attio-stage-sync
- browser-use
- business-mentor-advisor
- candidate-list
- candidate-sourcing
- clay-table-builder
- client-fulfillment
- color-expert
- community-os
- community-roundup
- competitor-research
- content-os
- copy-engine
- cost-control
- email-deliverability
- email-writer
- emil-design-eng
- event-planner
- find-animation-opportunities
- graphic-generation
- gtm-delivery
- gtm-engine
- gtme-training
- humanizer
- impeccable
- improve-animations
- launch-plan
- list-quality-scorecard
- market-pulse
- newsletter-writer
- outbound-os-claude
- outbound-os-setup
- personalization-subagent-pattern
- pick-ui-library
- pipeline-cleanup
- pipeline-nudge
- proposal-followup-sequence
- proposal-generator
- prototype
- qa-deck-generator
- qa-topic-scout
- research
- review-animations
- rgtm-outbound
- roadmap-generator
- scroll-craft
- seo-council
- seo-engine
- skool-classroom
- sourcing-os
- stardex
- subject-lines
- taste
- website
- youtube-content
- youtube-planner

Plus `.claude/agents/` (research + the two ContentOS QA gates), `.claude/rules/`, and `context/` (business context, no finance).

> Snapshot of Reyhan's workspace. Improvements flow one way (his workspace -> here) on every update. Open an issue/PR to suggest changes.
