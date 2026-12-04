# Hiyoru Skills

个人 Agent Skills 仓库。每个 Skill 存放在 `skills/<name>/`，入口为 `SKILL.md`。本仓库沿用 [Sentry Skills](https://github.com/getsentry/skills) 的目录和发布方式，并遵循 [Agent Skills 规范](https://agentskills.io/specification)。

## 创建和维护

在仓库根目录运行以下命令。维护脚本使用 [uv](https://docs.astral.sh/uv/getting-started/installation/) 和 Python 3.11–3.14。

```bash
uv run scripts/skills.py new review-notes \
  --description '整理代码评审意见并汇总待办。适用于复盘 PR 评审结果。'
```

编辑生成的 `skills/review-notes/SKILL.md`，补上实际流程和判断条件。创建、改名、删除或修改 `description` 后，刷新目录并校验。

```bash
uv run scripts/skills.py sync
uv run scripts/skills.py check
```

`sync` 校验各 Skill 的元数据并刷新下方表格。`check` 执行相同校验并检查表格是否过期。GitHub Actions 会在 PR 和推送到 `main` 时运行 `check`。内容编写与试用方法见 [维护指南](CONTRIBUTING.md)。

## Skill 目录

<!-- skills:start -->

| Skill | 说明 |
| --- | --- |
| [chinese-work-docs](skills/chinese-work-docs/SKILL.md) | 用于起草、整理和润色中文工作文档，包括产品技术文档、操作指南、会议纪要、工作汇报、项目方案、评审材料和复盘。也用于根据作者样稿提炼或更新文风规则。 |
| [industry-investment-research](skills/industry-investment-research/SKILL.md) | 用于研究指定行业中哪些上市公司值得长期持有、什么价格值得买入，或在财报和重大变化后复核投资判断。适用于同业比较、公司估值和一页投资备忘录。 |
| [maintain-skills](skills/maintain-skills/SKILL.md) | Use when creating, updating, renaming, or removing a Skill in the Hiyoru Skills repository, or when its README catalog is out of date. |

<!-- skills:end -->

## 安装

### Codex 和其他 Agent

使用 [Skills CLI](https://github.com/vercel-labs/skills) 从本地仓库安装。以下命令在本仓库根目录列出可用 Skill，并将 `maintain-skills` 安装到 Codex 的用户级目录。

```bash
npx skills add . --list
npx skills add . --agent codex --skill maintain-skills --global
```

在 Codex 中可用 `$maintain-skills` 显式调用。发布到 GitHub 后，可以把命令中的 `.` 换成 `OWNER/REPO`。

### Claude Code

在本仓库根目录添加本地 marketplace 并安装插件。

```bash
claude plugin marketplace add "$PWD"
claude plugin install hiyoru-skills@hiyoru-skills
```

在 Claude Code 中可用 `/hiyoru-skills:maintain-skills` 显式调用。发布到 GitHub 后，可以把 marketplace 的本地路径换成 `OWNER/REPO`。
