# 変更履歴管理（changeLogs/）

このディレクトリには、Agent・Skill・設定ファイルの変更履歴が自動的に記録されます。

## 自動記録の対象

| 対象 | パス |
|------|------|
| Agent定義 | `.claude/agents/*.md` |
| Skill定義 | `.claude/skills/*.md` |
| 設定ファイル | `.claude/settings.json` |
| Claude MD | `CLAUDE.md` |

## 記録のタイミング

- **Claude Code使用時**: Write/Editツールの実行後に自動記録
- **Claude Code外**: git commit後に自動記録

## ログファイルの命名規則

```
{YYYYMMDD}_{HHMMSS}_{変更種別}_{操作}.md
```

### 変更種別
- `agent` - `.claude/agents/`配下
- `skill` - `.claude/skills/`配下
- `settings` - `.claude/settings.json`
- `claude-md` - `CLAUDE.md`

### 操作
- `add` - 新規作成
- `modify` - 変更
- `delete` - 削除

### 例
```
20260126_143025_agent_add.md
20260126_150000_skill_modify.md
```

## ログファイルのフォーマット

```markdown
# 変更履歴

## 基本情報

| 項目 | 内容 |
|------|------|
| 日時 | 2026-01-26 14:30:25 |
| 変更種別 | Agent |
| 操作 | 追加 |
| 対象ファイル | `.claude/agents/new-agent.md` |

## 変更内容

### 変更の概要
（自動生成される変更の説明）

### 変更差分（modify/deleteの場合）
（git diffから抽出）
```

## セットアップ

### git hooksの設定（Claude Code外での変更検知用）

```bash
./scripts/setup-git-hooks.sh
```

このスクリプトを実行すると、`.git/hooks/post-commit`が設定され、git commit時に対象ファイルの変更が自動記録されます。

## 注意事項

- ログファイルは手動で編集しないでください
- 不要なログは削除しても問題ありません
- このディレクトリ内のファイルはgitにコミットされます
