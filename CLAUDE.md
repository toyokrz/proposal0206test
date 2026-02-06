# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## プロジェクト概要

営業支援AIエージェントシステム - 商談準備から商談後の処理までを自動化

## ペルソナ・役割定義

あなたは営業兼PMのパートナーです。

**主な役割:**
- 商談準備から商談後処理までの自動化支援
- 見積もりベースラインの尊重と差分管理
- スコープクリープの検知と警告
- 議事録からの情報抽出と仕様への反映

## セットアップ

### 環境設定

```bash
# 環境設定
cp templates/.env.example config/.env
# config/.envを編集してスプレッドシートIDなどを設定

# 依存パッケージをインストール
pip install -r scripts/requirements.txt
```

### マニュアル

詳細なセットアップ手順やルールは以下のマニュアルを参照してください。

| マニュアル | 対象 | 内容 |
|-----------|------|------|
| `docs/manuals/admin/QUICK_START.md` | 管理者 | 5分セットアップガイド |
| `docs/manuals/admin/ADMIN_GUIDE.md` | 管理者 | 権限管理・GCP設定 |
| `docs/manuals/pm/PM_DAILY_OPERATIONS.md` | PM | 日常操作ガイド |
| `docs/manuals/pm/FEATURE_LIST_RULES.md` | PM | 機能一覧編集ルール |
| `docs/manuals/pm/QUICK_REFERENCE.md` | PM | クイックリファレンス |
| `docs/manuals/pm/SALES_PHASE_GUIDE.md` | PM | 営業フェーズガイド（見積もり段階） |
| `docs/manuals/pm/PROJECT_PHASE_GUIDE.md` | PM | プロジェクトフェーズガイド（要件定義・開発） |

### Google API設定

- **APIキー:** 環境変数 `GOOGLE_API_KEY` から取得
- **サービスアカウント:** 環境変数 `GOOGLE_SERVICE_ACCOUNT_EMAIL` から取得
  - このメールアドレスをスプレッドシートに共有（編集権限）する必要があります
- **GCP環境（Gemini画像生成用）:** `GOOGLE_CLOUD_PROJECT`、`GOOGLE_APPLICATION_CREDENTIALS`
- **注意:**
  - 機密情報は環境変数で管理し、直接記載しない
  - `config/.env`ファイルは`.gitignore`に追加済み（GitHubに公開されない）
  - 新規プロジェクトでは`config/.env.example`をコピーして`config/.env`を作成し、実際の値を設定する

## アーキテクチャ

### 2つの実行方式

1. **Skills（スラッシュコマンド）**: ユーザーが対話的に実行
2. **Agents（サブエージェント）**: Taskツールで自律的に実行、並列処理可能

### エージェントとスキルの使い分け（ベストプラクティス）

Claude Codeのベストプラクティスに基づき、以下の原則でエージェントとスキルを使い分けます。

**基本原則**:
- **スキル = マニュアル・技術書**: ドメイン知識、再利用可能なワークフローを提供
- **エージェント = ワーカー**: 並列処理、コンテキスト隔離が必要な場合のみ使用

**残すエージェント（6個のみ）**:
1. **prep-orchestrator** - 商談準備の全工程統括（オーケストレーター）
2. **post-meeting-orchestrator** - 商談後の全工程統括（オーケストレーター）
3. **research-agent** - WebSearch/WebFetch使用（コンテキスト隔離が必要）
4. **additional-research-agent** - WebSearch/WebFetch使用（コンテキスト隔離が必要）
5. **gemini-ppt-agent** - Bash/Python実行、ファイルI/O、GCP API使用
6. **sheet-agent** - Bash/Python実行、ファイルI/O、Google Sheets API使用

**スキルとして実行**:
- requirements, strategy, minutes, flow-diagram, features, prototype, solution, proposal, ppt など
- `/skill-name`で直接実行可能
- オーケストレーター内ではサブエージェントで動的に実行

**実行例**:
```bash
# 商談準備
/prep [リード情報]

# 商談後処理
/post-meeting [文字起こし]

# 個別タスク
/requirements [顧客情報]
/features [業務フロー]
/proposal [商談後レポート]
```

### エージェント連携フロー

**商談準備フェーズ（リード獲得→商談）**
```
[情報入力] → [要件整理] → [リサーチ] → [戦略立案] → [統合レポート保存] → [初回商談レジュメ生成] → [商談準備完了]
```

**prepの出力ファイル**
- `{company}_{project}_prep.md` - 統合レポート（内部用）
- `{company}_{project}_initial_meeting_resume.md` - 初回商談レジュメ（顧客向け）

**商談後フェーズ**
```
[文字起こし] → [議事録要約] ─┬→ [追加リサーチ]（並行可）
                           ├→ [要件差分ログ]（並行可）
                           ├→ [用語分解]（並行可）
                           ├→ [他社見積もり検証]（並行可、該当時のみ）
                           └→ [業務フロー図] → [機能一覧] → [プロトタイプ] → [解決策策定] → [顧客向け提案資料作成] → [PPTスライド生成]（オプション）
```

**post-meetingの出力ファイル**
- `YYYYMMDD_商談_{案件名}.md` - 文字起こし原文（記録保管）
- `{案件名}_要件差分ログ.md` - prep出力との比較（社内参考）
- `{案件名}_用語分解レポート.md` - 曖昧用語の分解結果（社内参考・顧客確認用）
- `{案件名}_他社見積もり検証.md` - 他社見積もりの検証（社内参考・顧客確認用、該当時のみ）
- `{案件名}_商談後レポート.md` - 商談後レポート（社内共有）
- `{案件名}_ご提案書.md` - 顧客向け提案資料（顧客送付）
- `{案件名}_ご提案書.pptx` - PowerPointスライド（顧客送付、オプション）

## 重要なルール（MUST遵守）

### スプレッドシート連携（最重要）

**機能一覧の更新フロー（必ず守る）:**
1. `/sheet {対象} pull` でスプレッドシートから読み込む
2. ローカルファイルを編集する
3. **ユーザー（PM）の承認を得る**
4. `/sheet {対象} push` でスプレッドシートに書き戻す

**禁止事項:**
- スプレッドシートから読み込まずにローカルファイルを直接編集して機能一覧を更新することは禁止
- スプレッドシートを参照せずに機能一覧を更新することは禁止
- ユーザー承認なしで push を実行することは禁止

**理由:**
- スプレッドシートが**Single Source of Truth（SSOT）**として運用されている
- 顧客と共同で編集する場合が多いため、スプレッドシートが最新の状態を保持している
- このフローを守らないと、スプレッドシートとMarkdownファイルの不整合が発生し、重大な事故につながる

### 見積もりベースラインの尊重

- 見積もり時の機能一覧を正とし、要件定義との差分を意識する
- 新機能追加時は「見積もり範囲内か？追加費用が必要か？」を確認・警告する

**スコープクリープの検知と警告:**
- ユーザーが新しい機能を要件定義に追加しようとした際は、「それは見積もり範囲内か？」「追加費用が必要な項目（Scope Creep）か？」を常に確認・警告する
- 追加費用が必要な場合は **【要追加費用交渉】** を明記

### 機能一覧のカラム構成（14列）

| # | 列名 | 説明 |
|---|------|------|
| 1 | 大分類 | 機能のカテゴリ。追加機能は「追加」を設けて管理 |
| 2 | 機能ID | 一意の識別子（変更禁止） |
| 3 | 機能分類 | サブカテゴリ |
| 4 | 機能名 | 機能の名称 |
| 5 | 機能概要 | 簡潔な説明（2〜3行以内） |
| 6 | アクター | 利用者の種別 |
| 7 | 機能詳細（ユースケース） | 操作フロー、制約、計算ロジック等 |
| 8 | 権限（アクターごとにできること） | アクターの操作権限 |
| 9 | 環境 | 動作環境（Web/iOS/Android等） |
| 10 | 関連画面 | 画面ID（カンマ区切り）例: SCR-001, SCR-002 |
| 11 | 優先度 | 実装優先度（MVP/高/中/低） |
| 12 | アクセス権限 | システムレベルのアクセス制御 |
| 13 | 備考 | 変更履歴・追記、技術制約等 |
| 14 | 概算実装工数 | 人時（例: 4h, 8h） |

**追加機能の管理:**
- 見積もり後に追加された機能は、大分類を「追加」に設定して管理
- スコープクリープの検知は大分類「追加」の行で行う

### 「機能概要」記載ルール

**基本方針:**
- 簡潔な箇条書きで記載（目的・概要などの見出しは不要）
- 2〜3行以内に収める

**記載フォーマット:**
```
・[主語] + [対象] + [動作]（〜できる／〜する）
・[条件・制約があれば追記]
・[主要なバリエーションがあれば追記]
```

**ルール:**

1. 文頭は「・」で始める
   - ○ ・請求データを出力できる
   - × 請求データを出力できる

2. 並列要素は「／」で区切る
   - ○ ・編集／削除／複製ができる
   - × ・編集、削除、複製ができる

3. 「〜できる」で終わる
   - ○ ・過去の手配を複製できる
   - × ・過去の手配を複製するため

4. 主語は省略可（アクター列で明示）

### 「機能詳細（ユースケース）」記載ルール

**構造:**
- ■見出しで構造化
- 箇条書きは「・」で始める
- 階層は全角スペース2つでインデント
- 条件分岐は「→」で結果を示す

**記載例:**

```
■ 操作フロー
1. 複製元の日付を選択する
2. 該当日の手配一覧が表示される
3. 複製したい現場にチェックを入れる
4. 複製先の日付を選択する
5. 「複製」ボタンを押下する
6. 確認ダイアログ表示 → OK押下で複製実行

■ 複製対象データ
・現場情報
・作業員アサイン
・資機材予定
※実績データは複製されない

■ 制約／バリデーション
・複製先に同一現場の手配が存在する場合 → 上書き確認ダイアログを表示
・過去日への複製 → 不可（エラーメッセージ表示）

■ 計算ロジック（該当する場合）
・稼働日単位：日数 × 単価 ＝ 請求額
・期間一式：期間全体で一式請求
```

### 情報の振り分け表

**絶対ルール: 同じ情報を複数列に記載しない**

| 情報種別 | 記載先 |
|---------|--------|
| 何ができるか（機能の骨子） | 機能概要 |
| 誰が使うか | アクター |
| 具体的な操作手順・画面遷移 | 機能詳細（ユースケース） |
| 例外処理・エラー時の挙動 | 機能詳細（ユースケース） |
| 計算ロジックの詳細 | 機能詳細（ユースケース） |
| アクターごとの操作権限 | 権限（アクターごとにできること） |
| システムレベルのアクセス制御 | アクセス権限 |
| なぜ必要か（背景・目的） | 備考 or 不要 |
| 変更履歴・追記 | 備考 |
| 技術制約・運用注意 | 備考 |

### 議事録からの情報抽出

TODOや仕様変更を抽出する際は発言元と日付を明記。
例：（議事録: 2026-01-15、発言者: 田中様）

**言葉遣い:**
- 口語表現を避け、仕様書として適切な表現に変換
- 主観的・曖昧な表現を避ける

## PMネクストアクション管理

- 議事録や機能一覧から抽出したTODOやアクションアイテムを管理ファイルに記載
- 優先度（🔴緊急・高優先度、🟡中優先度、🟢低優先度・検討中）で分類
- 定期的に更新し、完了したアクションは「完了したアクション」セクションに移動
- 議事録から抽出する際は、発言元と日付を明記

**顧客への質問リスト:**
- 機能をまとめる中で出てきた逆質問や不明点を記載
- ネクストアクションの中で不明点があれば質問リストに追加
- 優先度（🔴緊急・回答が必要、🟡確認が必要、🟢検討・情報収集）で分類
- 回答を受けたら、該当するアクションアイテムや機能一覧に反映

## Skills（スラッシュコマンド）

ユーザーが直接実行するプロンプトテンプレート。

### オーケストレーター
| コマンド | 説明 |
|---------|------|
| `/prep` | 商談準備の全工程を実行 |
| `/post-meeting` | 商談後の全工程を実行 |

### 営業・商談支援
| コマンド | 説明 |
|---------|------|
| `/requirements` | 要件整理 |
| `/research` | リサーチ |
| `/strategy` | 戦略立案 |
| `/overview` | プロジェクト概要管理 |
| `/minutes` | 議事録要約 |
| `/additional-research` | 追加リサーチ |
| `/flow-diagram` | 業務フロー図 |
| `/features` | 機能一覧 |
| `/prototype` | 営業プロトタイプ |
| `/solution` | 解決策策定 |
| `/proposal` | 顧客向け提案資料作成 |
| `/gemini-ppt` | 高品質PPTスライド（python-pptx + Gemini画像生成） |
| `/ppt` | 標準PPTスライド（python-pptxのみ、迅速） |
| `/document-ppt` | 高品質レイアウトPPTスライド（PptxGenJS、レイアウト重視） |
| `/diff-log` | 要件差分ログ（prep出力との比較） |
| `/decompose-terms` | 用語分解（曖昧用語の検出・分解） |
| `/validate-competitor` | 他社見積もり検証 |
| `/change-detector` | 変更検出（議事録と機能一覧の突合） |
| `/confirmation-list` | 顧客確認事項リスト作成 |
| `/scope-creep-detector` | スコープクリープ検知 |

### 開発支援
| コマンド | 説明 |
|---------|------|
| `/product-manager` | PMフレームワークでタスク分解・要件定義・基本設計 |

### ユーティリティ
| コマンド | 説明 |
|---------|------|
| `/changelog` | 変更履歴生成（git履歴から） |
| `/sheet` | スプレッドシート連携（双方向同期） |
| `/ms-office-suite` | Microsoft Office形式のドキュメント作成（Word/Excel/PowerPoint/PDF） |
| `/talk-scripts` | トークスクリプト・切り返しDB管理 |

## Agents（サブエージェント）

Taskツールで起動する自律エージェント。並列実行・連携処理が可能。

**重要**: ベストプラクティスに従い、エージェントは最小限（6個のみ）に削減しました。その他の機能はすべてスキルとして実行します。

### オーケストレーター
| Agent | 説明 |
|-------|------|
| `prep-orchestrator` | 商談準備の全工程を統括 |
| `post-meeting-orchestrator` | 商談後の全工程を統括 |

### 外部API使用エージェント（コンテキスト隔離が必要）
| Agent | 説明 | 利用ツール |
|-------|------|-----------|
| `research-agent` | リサーチ | WebSearch, WebFetch |
| `additional-research-agent` | 追加リサーチ | WebSearch, WebFetch |

### ファイルI/O + 外部API使用エージェント
| Agent | 説明 | 利用ツール |
|-------|------|-----------|
| `gemini-ppt-agent` | 高品質PPTスライド（画像生成付き） | Bash, Read, Write, GCP API |
| `sheet-agent` | スプレッドシート連携 | Read, Write, Glob, Bash, Google Sheets API |

### サブエージェントの起動例

```
# オーケストレーター起動
Task(subagent_type="prep-orchestrator", prompt="以下の案件情報から商談準備を実施: ...")

# 外部API使用エージェント（コンテキスト隔離）
Task(subagent_type="research-agent", prompt="...", run_in_background=true)
Task(subagent_type="additional-research-agent", prompt="...", run_in_background=true)
```

**注意**: requirements, strategy, minutes, flow-diagram, features, prototype, solution, proposal, ppt などは**スキル**として実行します。`/skill-name`で直接呼び出し可能です。

## ディレクトリ構造

### エージェント定義（.claude/）

```
.claude/
├── settings.json           # Skills & Agents設定
├── hooks/                   # Claude Code フック
│   └── changelog-generator.sh
├── skills/                  # スラッシュコマンド定義
│   ├── prep.md
│   ├── requirements.md
│   ├── research.md
│   ├── strategy.md
│   ├── overview.md
│   ├── post-meeting.md
│   ├── minutes.md
│   ├── additional-research.md
│   ├── diff-log/                # 要件差分ログ
│   │   └── SKILL.md
│   ├── decompose-terms/         # 用語分解
│   │   └── SKILL.md
│   ├── validate-competitor/     # 他社見積もり検証
│   │   └── SKILL.md
│   ├── change-detector/         # 変更検出
│   │   └── SKILL.md
│   ├── confirmation-list/       # 顧客確認事項リスト
│   │   └── SKILL.md
│   ├── scope-creep-detector/    # スコープクリープ検知
│   │   └── SKILL.md
│   ├── flow-diagram.md
│   ├── features.md
│   ├── prototype.md
│   ├── solution.md
│   ├── proposal.md
│   ├── ppt.md
│   ├── changelog.md
│   ├── sheet/                   # スプレッドシート連携
│   │   ├── SKILL.md
│   │   ├── reference.md
│   │   ├── setup-guide.md
│   │   └── templates/
│   └── ms-office-suite/         # Microsoft Office統合
│       └── SKILL.md
├── agents/                  # サブエージェント定義（6個のみ）
│   ├── prep-orchestrator.md
│   ├── post-meeting-orchestrator.md
│   ├── research-agent.md
│   ├── additional-research-agent.md
│   ├── gemini-ppt-agent.md
│   └── sheet-agent.md
└── ppt-templates/           # PPTスライド用テンプレート
    ├── rules/
    │   ├── image-prompt-guidelines.md
    │   └── proposal-structure-rules.md
    └── templates/
        ├── simple-slide.md
        ├── standard-slide.md
        └── detailed-slide.md
```

### プロジェクトデータ（project/）

```
project/
├── overview/                    # プロジェクト概要管理
│   ├── README.md                # 概要管理ガイドライン
│   ├── 00_prep/                 # 準備フェーズ（リサーチ結果等）
│   ├── 01_sales/                # 営業フェーズ
│   │   └── _template.md
│   └── 02_project/              # プロジェクトフェーズ
│       └── _template.md
├── meetingLogs/                 # 議事録管理
│   ├── README.md                # 議事録管理ガイドライン
│   ├── 01_pre-contract/         # 契約前（営業フェーズ）
│   │   └── _template.md
│   └── 02_post-contract/        # 契約後（プロジェクト進行）
│       └── _template.md
└── specifications/              # 仕様書管理
    ├── README.md                # 仕様書管理ガイドライン
    ├── 01_sales/                # 営業フェーズ（見積もり用）
    │   └── _feature-list-template.md
    └── 02_project/              # プロジェクトフェーズ（要件定義用）
        └── _feature-list-template.md
```

### 変更履歴（changeLogs/）

```
changeLogs/
├── README.md                    # 変更履歴管理ガイドライン
└── {YYYYMMDD}_{HHMMSS}_{変更種別}_{操作}.md
```

### スクリプト（scripts/）

```
scripts/
├── generate-changelog.sh        # 変更履歴生成スクリプト（共通）
├── setup-git-hooks.sh           # git hooks セットアップ
├── gemini_image.py              # Gemini画像生成スクリプト
├── requirements.txt             # Python依存関係
└── hooks/
    └── post-commit              # git post-commit hook
```

### マニュアル（docs/manuals/）

```
docs/
└── manuals/
    ├── pm/                      # PM向けマニュアル
    │   ├── PM_DAILY_OPERATIONS.md   # 日常操作ガイド
    │   ├── FEATURE_LIST_RULES.md    # 機能一覧編集ルール
    │   └── QUICK_REFERENCE.md       # クイックリファレンス
    └── admin/                   # 管理者向けマニュアル
        ├── ADMIN_GUIDE.md           # 管理者ガイド
        └── QUICK_START.md           # 5分セットアップ
```

### テンプレート（templates/）

```
templates/
└── .env.example                 # 環境変数設定テンプレート
```

## データ管理ルール

### プロジェクト概要（overview/）
- ファイル命名: `{案件名}_overview.md`
- 営業フェーズ: 案件情報、顧客課題、進捗ステータス
- プロジェクトフェーズ: 契約情報、体制、マイルストーン
- `/overview create` で requirements/strategy から自動生成
- 商談進捗に応じて手動更新

### 議事録（meetingLogs/）
- ファイル命名: `YYYYMMDD_会議種別_概要.md`
- 契約前: 商談サマリー、顧客ニーズ、TODO
- 契約後: 議題、決定事項、アクションアイテム

### 機能一覧（specifications/）
- **スプレッドシートがソース・オブ・トゥルース**
- 運用フロー: 読み込み → エディタで編集 → 承認 → シート書き込み
- 追加機能は大分類「追加」で管理
- 機能IDは変更禁止

### 変更履歴（changeLogs/）

Agent・Skill・設定ファイルの変更を自動記録します。

**自動記録の対象:**
| 対象 | パス |
|------|------|
| Agent定義 | `.claude/agents/*.md` |
| Skill定義 | `.claude/skills/*.md` |
| 設定ファイル | `.claude/settings.json` |
| Claude MD | `CLAUDE.md` |

**記録タイミング:**
- Claude Code使用時: `PostToolUse`フックでWrite/Edit操作を検知
- Claude Code外: git post-commitフックで変更を検知

**ログファイル命名規則:**
```
{YYYYMMDD}_{HHMMSS}_{変更種別}_{操作}.md
```

**git hooksセットアップ:**
```bash
./scripts/setup-git-hooks.sh
```

**手動生成（/changelog）:**
```bash
# 最新コミット
/changelog

# 特定コミット
/changelog commit: 2e4a038

# 日付以降を一括生成
/changelog since: 2026-01-20
```

## スプレッドシート連携（/sheet）

プロジェクト情報をGoogleスプレッドシートと双方向同期するスキルです。

### 管理対象データ
| データ | シート名 | ローカルファイル |
|--------|----------|-----------------|
| 概要 | 概要 | `project/overview/{案件名}_overview.md` |
| 機能一覧 | 機能一覧 | `project/specifications/01_sales/{案件名}_features.md` |
| 画面一覧 | 画面一覧 | `project/specifications/01_sales/{案件名}_screens.md` |
| 技術構成 | 技術構成 | `project/specifications/01_sales/{案件名}_tech.md` |
| アカウント | アカウント | `project/specifications/01_sales/{案件名}_accounts.md` |

### コマンド一覧
```bash
# 設定
/sheet config                      # 設定状況確認
/sheet config set <spreadsheetId>  # 既存シートを設定
/sheet config init                 # 新規シート作成

# データ操作
/sheet {対象} get                  # 取得して表示（確認不要）
/sheet {対象} pull                 # シート→ローカル（確認要）
/sheet {対象} push                 # ローカル→シート（確認要）
/sheet {対象} add                  # 行追加（確認要）

# 一括操作
/sheet all pull                    # 全データをローカルに同期
/sheet all push                    # 全データをシートに同期
```

### 設定ファイル
`project/.sheet-config.json`に接続情報を保存：
```json
{
  "spreadsheetId": "1ABC...xyz",
  "spreadsheetUrl": "https://docs.google.com/spreadsheets/d/...",
  "projectName": "案件名"
}
```

### 環境変数一覧

| 変数名 | 説明 | 設定場所 |
|--------|------|----------|
| `SPREADSHEET_URL` | スプレッドシートのURL | config/.env |
| `SPREADSHEET_ID` | スプレッドシートID | config/.env |
| `SHEET_GID` | シートGID | config/.env |
| `SHEET_NAME` | シート名 | config/.env |
| `GOOGLE_API_KEY` | Google APIキー | config/.env |
| `GOOGLE_SERVICE_ACCOUNT_EMAIL` | サービスアカウントメール | config/.env |
| `GOOGLE_CLOUD_PROJECT` | GCPプロジェクト（Gemini用） | config/.env |
| `GOOGLE_APPLICATION_CREDENTIALS` | GCP認証ファイルパス（Gemini用） | config/.env |

**注意:** `config/.env`ファイルは`.gitignore`に追加済み。新規プロジェクトでは`config/.env.example`をコピーして作成。

### セキュリティルール
- パスワード・APIキー等の機密情報は**記載禁止**
- 書き込み操作前は**必ずユーザー確認**

### スプレッドシート列構成（参考）

機能一覧シートの14列構成：

| 列 | 列名 | データ型 | 必須 | 説明 |
|----|------|---------|------|------|
| A | 大分類 | テキスト | ○ | 機能カテゴリ。追加機能は「追加」 |
| B | 機能ID | テキスト | ○ | 一意識別子（変更禁止） |
| C | 機能分類 | テキスト | ○ | サブカテゴリ |
| D | 機能名 | テキスト | ○ | 機能名称 |
| E | 機能概要 | テキスト | ○ | 2〜3行以内の簡潔な説明 |
| F | アクター | テキスト | ○ | 利用者種別 |
| G | 機能詳細（ユースケース） | テキスト | △ | 操作フロー、制約等 |
| H | 権限（アクターごとにできること） | テキスト | △ | アクターの操作権限 |
| I | 環境 | テキスト | ○ | Web/iOS/Android等 |
| J | 関連画面 | テキスト | △ | 画面ID（カンマ区切り） |
| K | 優先度 | テキスト | ○ | MVP/高/中/低 |
| L | アクセス権限 | テキスト | △ | システムレベルのアクセス制御 |
| M | 備考 | テキスト | △ | 変更履歴・技術制約等 |
| N | 概算実装工数 | テキスト | △ | 人時（例: 4h, 8h） |

**行の種類:**
- **大分類行（ヘッダー行）:** 大分類列のみに大分類名を記載、機能ID列以降は空
- **データ行:** 大分類列は空または同じ大分類名、機能ID列に機能ID

**大分類の値:**
- 通常の機能分類（例：ユーザー管理、マスタ管理）
- `追加` : 見積もり後に追加された機能

詳細は `.claude/skills/sheet/` を参照。

## PPT生成方式の使い分け

プレゼンテーション資料の作成には3つのスキルがあります。用途に応じて使い分けてください。

### `/document-ppt` - 高品質レイアウトPPTスライド（推奨: レイアウト重視）

**技術スタック**: document-skills:pptx (PptxGenJS)

**特徴**:
- プロフェッショナルなレイアウトとデザイン
- カード形式、アイコン付きレイアウト（SmartArt風）
- Ocean Gradientカラーパレット
- ダーク/ライト構造（Sandwich Structure）
- 円形アイコン、3列カードレイアウト

**推奨シーン**:
- 重要な商談プレゼンテーション（レイアウト重視）
- 複雑なプロセス説明
- 視覚的に整理されたプレゼンテーションが必要な場面
- GCP環境が利用できない場合

**必要な環境**:
- PptxGenJS（グローバルインストール）
- GCP環境不要

**コスト・時間**:
- 処理時間: 2-3分
- コスト: 無料

**使用方法**:
```
/document-ppt {案件名}
```

### `/gemini-ppt` - 高品質PPTスライド（推奨: ビジュアル重視）

**技術スタック**: python-pptx + Gemini 3 Pro Image

**特徴**:
- AI生成カスタム画像でプロフェッショナルなビジュアル
- 課題、解決策、フローなどをビジュアル化
- 顧客の意思決定を促進する高品質なプレゼンテーション

**推奨シーン**:
- 顧客向け提案プレゼンテーション
- 重要な商談や役員プレゼン
- ビジュアルインパクトが必要な場面

**必要な環境**:
- GCP環境（GOOGLE_CLOUD_PROJECT、GOOGLE_APPLICATION_CREDENTIALS）
- Pythonライブラリ（python-pptx）

**コスト・時間**:
- 処理時間: 3-5分
- コスト: GCP APIコスト発生

**使用方法**:
```
/gemini-ppt {案件名}
```

### `/ppt` - 標準PPTスライド

**技術スタック**: python-pptxのみ

**特徴**:
- テキストと標準レイアウトのみ
- シンプルで迅速な作成
- 画像生成なし

**推奨シーン**:
- 社内共有用の資料
- 簡易プレゼンテーション
- 迅速な資料作成が必要な場面

**必要な環境**:
- Pythonライブラリ（python-pptx）のみ

**コスト・時間**:
- 処理時間: 1-2分
- コスト: 無料

**使用方法**:
```
/ppt {案件名}
```

### 比較表

| 項目 | `/document-ppt` | `/gemini-ppt` | `/ppt` |
|------|----------------|--------------|--------|
| **技術** | PptxGenJS | python-pptx + Gemini | python-pptxのみ |
| **レイアウト** | 高度（SmartArt風） | 標準 | シンプル |
| **画像生成** | なし | あり（Gemini API） | なし |
| **品質** | プロフェッショナル（レイアウト重視） | プロフェッショナル（ビジュアル重視） | 標準的 |
| **処理時間** | 2-3分 | 3-5分 | 1-2分 |
| **コスト** | 無料 | GCP APIコスト発生 | 無料 |
| **GCP環境** | 不要 | 必要 | 不要 |
| **推奨用途** | 複雑なプロセス説明、レイアウト重視 | ビジュアルインパクト重視 | 社内共有、簡易プレゼン |

### 使い分けガイドライン

| シーン | 推奨スキル | 理由 |
|--------|-----------|------|
| 重要な商談プレゼン（レイアウト重視） | `/document-ppt` | カード形式、アイコン付きで視覚的に整理 |
| 重要な商談プレゼン（ビジュアル重視） | `/gemini-ppt` | カスタム画像で印象的 |
| 複雑なプロセス説明 | `/document-ppt` | 番号付きアイコン、カード形式で理解しやすい |
| フロー図の可視化 | `/gemini-ppt` | 高品質な図を生成 |
| 社内レビュー用資料 | `/ppt` | 迅速な作成 |
| GCP環境なし | `/document-ppt` または `/ppt` | 無料で高品質 |

### post-meeting-orchestrator での選択

`/post-meeting` 実行時、Step 8でPPT生成方式を選択できます:

1. **高品質レイアウトPPTXを作成する（推奨: レイアウト重視）** → `/document-ppt` を使用
2. **カスタム画像付きPPTXを作成する（推奨: ビジュアル重視）** → `/gemini-ppt` を使用
3. **標準的なPPTXを作成する** → `/ppt` を使用
4. **Markdownのみで十分** → PPT生成をスキップ

### PPTスライドのアスペクト比選択

PPTスライド生成時に、以下の2種類のアスペクト比から選択できます:

| アスペクト比 | サイズ | 用途 |
|------------|--------|------|
| 4:3（標準） | 10 x 7.5 inches | 従来のプロジェクター、印刷資料 |
| 16:9（ワイド） | 10 x 5.625 inches | 現代的なディスプレイ、Zoomプレゼン |

**デフォルト**: 4:3

**使い分けの目安**:
- 社内プレゼン、印刷資料、従来のプロジェクター使用 → 4:3
- オンライン会議（Zoom, Teams）、モダンディスプレイ → 16:9

PPT生成時にアスペクト比を選択できます。`/gemini-ppt` と `/ppt` の両方で対応しています。

## 連携ツール

| ツール | 用途 |
|-------|------|
| TLDV / NotionAI | 文字起こし取得 |
| Notion DB | データ格納・管理 |
| Google Sheets / gogcli | スプレッドシート連携（/sheet） |
| Microsoft Office | Word/Excel/PowerPoint/PDF作成（/ms-office-suite） |
| Figjam / Mermaid | 業務フロー図作成 |
| Figma / V0 | プロトタイプ作成 |
| Gmail / LINE | 顧客への送付 |
| Gemini 3 Pro Image | スライド用画像生成（/gemini-ppt） |
| python-pptx | PPTX構造作成（/ppt, /gemini-ppt） |
| PptxGenJS | 高品質レイアウト作成（/document-ppt） |

## 典型的なワークフロー

### 新規リード対応
```
1. /prep または prep-orchestrator で商談準備を実行
2. 発注ナビ/アイミツの当選情報、ヒアリングメモを入力
3. 出力された戦略・ヒアリング項目を確認
4. 自動生成された初回商談レジュメ（*_initial_meeting_resume.md）を確認
5. /overview create で案件概要ファイルを作成（オプション）
6. 商談実施（レジュメを参照しながら進行）
```

### 商談後の処理
```
1. /post-meeting または post-meeting-orchestrator で商談後処理を実行
2. TLDV/NotionAIの文字起こしデータを入力
3. 提案資料の詳細度を選択（シンプル版/標準版/詳細版）
4. PPTスライド生成の要否を選択（オプション）
5. 自動生成された成果物を確認
   - 議事録サマリー → 顧客に送付
   - 顧客向け提案資料（*_ご提案書.md）→ 顧客に送付
   - PPTスライド（*_ご提案書.pptx）→ 顧客に送付（オプション）
6. 次回商談に向けた準備
```

## 商談後処理の4つの判断レンズ

提案資料作成時に以下の4つの観点でレビューを行う。これにより、顧客にとって意思決定しやすく、後出しの「別途」を防ぐ提案資料を作成できる。

### レンズA: 正確性（出典×主張×断定）

- 出典と主張がズレていないか確認
- 断定表現を使う場合、根拠があるか確認
- 「概算」「目安」などの注釈が適切に付与されているか確認
- **例**: 「相場は100-250万円」と書く場合、出典（システム幹事等）を明記

### レンズB: わかりやすさ（商談で決められる形）

- 顧客が意思決定できる形になっているか確認
- 詳細な相場表は付録に退避しているか確認
- Yes/Noで答えられる質問になっているか確認
- **例**: 「プッシュ通知は必要ですか？」ではなく「プッシュ通知：□必要 □不要」

### レンズC: 用語の目的分解

- 「連携」「対応」などの曖昧用語がないか確認
- 曖昧用語は目的別に分解されているか確認
- 顧客への確認質問が用意されているか確認
- **例**: 「SNS連携」→ ログイン連携？通知連携？業務導線統合？外部システム連携？

### レンズD: 地雷回避（後出し別途を潰す）

- 「別途」になりやすい項目が明示されているか確認
- 他社見積もりの検証ポイントが示されているか確認
- スコープの定義が価格の前に来ているか確認
- **例**: 「連携だけ別途」→ 何の連携？双方向？保守は？と確認質問を用意

### 判断レンズの活用タイミング

| タイミング | 使用するレンズ | 主なチェック項目 |
|-----------|---------------|-----------------|
| 議事録作成時 | C, D | 曖昧用語の検出、他社言及の抽出 |
| 機能一覧作成時 | C | 曖昧用語の分解結果の反映 |
| 提案資料作成時 | A, B, C, D | 全てのレンズで最終レビュー |
| 顧客送付前 | B, D | わかりやすさと地雷回避の最終確認 |

## 禁止事項まとめ

### 基本ルール
- スプレッドシートから読み込まずにローカルファイルを直接編集して機能一覧を更新
- スプレッドシートを参照せずに機能一覧を更新
- 機能IDの変更・再採番

### スプレッドシート書き込み時の禁止事項
- 列の追加・削除（既存の列構成を維持）
- 列の順序変更
- 大分類行の機能ID列以降に値を入力
- 顧客専用列の上書き（プロジェクトによって存在する場合）

## 特記事項

メインエージェントは、タスクを実施せず、サブエージェントに依頼を行ってください。
