# Luna Agent Skills

A collection of self-built skills for a personal AI agent (Luna), focused on reliability, safety and evidence-based work. Built and maintained by an independent developer who uses AI coding tools daily to build, review and automate an always-on personal agent.

## Skills

| Skill | What it does |
|---|---|
| anti_lazy | Anti-shortcut gates: no completion claims without evidence |
| free_api_first | Prefer free API routes, no silent upgrades to paid/self capability |
| violation_report | Self-report rule violations immediately |
| muse_doctor | Read-only health check: leaked secrets, dangerous instructions, broken skill frontmatter |
| muse_self_check | Audit agent memory, goals and schedules for bloat and rule conflicts |
| muse_skill_manager | Inventory and health-check installed skills |
| external_model_crosscheck | Cross-review important work with a second model |
| email_sweep_coverage | Full-coverage email sweep checklist |
| third_party_tool_claim_audit | Audit third-party tool claims before trusting them |
| muse_active_learning | When stuck, research a method instead of lowering the bar |
| muse_backup_guard | Backup integrity guard |
| muse_operations_guard | Operations safety guard |

Each skill is a `SKILL.md` playbook (some with stdlib-only Python helpers) following the Agent Skills format. They were written from real daily use: preventing fake completion, tracking token spend, verifying deployments, and keeping a long-running agent honest.

## Why

Long-running personal agents fail in predictable ways: claiming done without checking, silently switching to paid routes, bloating their own rulebooks. These skills encode the countermeasures as reusable, auditable playbooks.
