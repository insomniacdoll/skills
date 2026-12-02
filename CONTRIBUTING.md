# Skill 维护指南

## 编写 `SKILL.md`

目录名和 frontmatter 的 `name` 保持一致。名称使用小写字母、数字和单连字符，最多 64 个字符。`description` 最多 1024 个字符，写明 Skill 提供的能力及适用场景。可以用实际请求里的用词帮助 Agent 识别何时调用。

正文写清预期产物、必要步骤和影响结果的判断条件。只有实际用到时才添加子目录。

| 目录 | 内容 |
| --- | --- |
| `scripts/` | 可重复执行的脚本，注明依赖和调用方式 |
| `references/` | 按需查阅的规则、格式或示例 |
| `assets/` | 输出时使用的模板或其他素材 |

用相对于 `SKILL.md` 的路径引用这些资源，并说明何时读取或执行。

## 更新和验证

1. 在目标 Agent 中试一条应该触发 Skill 的真实请求，再试一条相近但超出适用范围的请求。对照产物、触发行为和资源加载情况调整说明。
2. 对可执行脚本，用小样本验证输入、输出和常见的失败情况。
3. 新增、改名、删除 Skill 或修改说明后，运行 `uv run scripts/skills.py sync`。提交时把生成的 README 目录一起纳入变更。
4. 运行 `uv run scripts/skills.py check`。它检查目录、YAML frontmatter、必需字段、正文和 README 目录同步状态。触发质量和外部依赖仍需在目标 Agent 中试用。

Claude Code 插件从仓库根目录的 `skills/` 自动发现 Skill。若调整发布名称，记得同步 `.claude-plugin/` 的两个清单及 README 的安装命令。
