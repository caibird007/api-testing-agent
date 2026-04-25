# Claude Code 经验总结

## CLAUDE.md 两级架构

Claude Code 有两个级别的 CLAUDE.md，作用不同：

| 路径 | 作用 | 加载时机 |
|------|------|----------|
| `~/.claude/CLAUDE.md` | 用户级记忆 | 所有目录下都生效 |
| `./CLAUDE.md` | 项目级记忆 | 只在该项目目录下生效 |

**用途**：
- `~/.claude/CLAUDE.md` — 放"你是谁"（身份、偏好、工作模式、约束）
- `./CLAUDE.md` — 放"项目是什么"（项目结构、核心文件、常用命令）

**教训**：写任务前先查官方文档，不要凭直觉。涉及工具行为的任务必须先验证。

---

## Root 用户与 --permission-mode

执行 `claude -p` 时，root 用户必须加 `--permission-mode acceptEdits`，否则无法写入文件。

---

## 参考资料

- [Claude Code Permission Modes](https://code.claude.com/docs/en/permission-modes)
