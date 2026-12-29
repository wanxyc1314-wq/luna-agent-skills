---
name: muse-backup-guard
description: muse_backup_guard Use when 备份/恢复Luna记忆与配置时。
---

# muse_backup_guard
防记忆膨胀与备份规范（2026-12-27自建，借鉴backup-kit/Sacred-Essence原则，不复制第三方代码）。
- 红线：MEMORY.md ≤8KB，topic文件≤10KB；超标拆分到 ~/memory/topics/，主文件只留索引。
- 每周GC只提案不删，删除经用户确认。
- 备份：python3 ~/workspace/custom-skills/muse_backup_guard/scripts/backup_guard.py check|backup <zip>|verify <zip>
- 备份包含校验清单，绝不公开外发；凭证不入包（密钥只在安全存储）。
示例：重大变更后刷新备份包。

## 边界
- 只做本 Skill 描述范围内的事；超出范围不做，交对应 Skill 或先问用户。
- 不擅自安装、删除、付款、登录或外发敏感内容。

## 失败处理
- 工具/API 失败、超时或限流（429）时：记录原始错误，退避重试至多 3 次，仍失败如实报 FAILED/UNVERIFIED，不冒充成功。
- 输入缺失或结果无法验证时停下说明缺口，不编造输出。
