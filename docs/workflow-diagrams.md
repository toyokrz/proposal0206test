# 営業支援AIエージェント ワークフロー図

> **アーキテクチャ注記**: Claude Codeベストプラクティスに従い、エージェントは最小限（6個）に削減しました。
> - **スキル（/skill-name）**: ドメイン知識・再利用可能なワークフロー（マニュアル）
> - **エージェント**: 並列処理・コンテキスト隔離が必要な場合のみ使用（ワーカー）
>
> フロー図内の"-agent"表記は視覚的な表現です。実際の実装では、ほとんどが**スキルとして実行**されます。

## 1. 全体処理フロー図

```mermaid
flowchart TB
    subgraph prep["商談準備フェーズ（/prep）"]
        direction TB
        P1[情報入力] --> P2[requirements-agent<br/>要件整理]
        P2 --> P3[research-agent<br/>リサーチ]
        P3 --> P4[strategy-agent<br/>戦略立案]
        P4 --> P5[統合レポート保存<br/>*_prep.md]
        P5 --> P6[初回商談レジュメ生成<br/>*_initial_meeting_resume.md]
    end

    subgraph meeting["商談実施"]
        M1[商談<br/>TLDV/NotionAIで録音]
    end

    subgraph post["商談後フェーズ（/post-meeting）"]
        direction TB
        T1[文字起こしデータ] --> T2[minutes-agent<br/>議事録要約]

        T2 --> T3[additional-research-agent<br/>追加リサーチ]
        T2 --> T3a[diff-log-agent<br/>要件差分ログ]
        T2 --> T3b[term-decomposition-agent<br/>用語分解]
        T2 --> T3c{他社言及あり?}
        T3c -->|Yes| T3d[competitor-validation-agent<br/>他社見積もり検証]

        T3 --> T4[flow-diagram-agent<br/>業務フロー図]
        T3a --> T4
        T3b --> T4
        T3c -->|No| T4
        T3d --> T4

        T4 --> T5[features-agent<br/>機能一覧]
        T5 --> T6[prototype-agent<br/>営業プロトタイプ]
        T6 --> T7[solution-agent<br/>解決策策定]
        T7 --> T8[proposal-agent<br/>顧客向け提案資料]
        T8 --> T9{PPT生成?}
        T9 -->|Yes| T10{生成方式?}
        T9 -->|No| T14[完了]
        T10 -->|レイアウト重視| T10a[document-ppt<br/>高品質レイアウト]
        T10 -->|画像重視| T11{GCP環境?}
        T10 -->|標準| T13[ppt-agent<br/>アスペクト比指定]
        T11 -->|準備済み| T12[gemini-ppt-agent<br/>画像+アスペクト比]
        T11 -->|なし| T13
        T10a --> T14
        T12 --> T14
        T13 --> T14
    end

    prep --> meeting --> post
```

---

## 2. 商談後フェーズ詳細フロー図

```mermaid
flowchart TB
    subgraph input["入力"]
        I1[文字起こしデータ]
        I2[prep出力<br/>*_prep.md]
    end

    subgraph phase1["Phase 1: 分析（並列実行）"]
        direction LR
        A1[minutes-agent<br/>議事録要約]
    end

    subgraph phase2["Phase 2: 深掘り（並列実行）"]
        direction LR
        B1[additional-research-agent<br/>追加リサーチ]
        B2[diff-log-agent<br/>要件差分ログ]
        B3[term-decomposition-agent<br/>用語分解]
        B4[competitor-validation-agent<br/>他社見積もり検証]
    end

    subgraph phase3["Phase 3: 設計（順次実行）"]
        direction TB
        C1[flow-diagram-agent<br/>業務フロー図]
        C2[features-agent<br/>機能一覧]
        C3[prototype-agent<br/>営業プロトタイプ]
    end

    subgraph phase4["Phase 4: 提案（順次実行）"]
        direction TB
        D1[solution-agent<br/>解決策策定]
        D2[proposal-agent<br/>顧客向け提案資料]
        D3{PPT生成方式?}
        D3a[document-ppt<br/>高品質レイアウト]
        D3b[gemini-ppt-agent<br/>画像付きPPTX]
        D3c[ppt-agent<br/>標準PPTX]
    end

    I1 --> A1
    I2 --> B2

    A1 --> B1
    A1 --> B2
    A1 --> B3
    A1 --> B4

    B1 --> C1
    B2 --> C1
    B3 --> C1
    B4 --> D1

    C1 --> C2 --> C3 --> D1 --> D2 --> D3
    D3 -->|レイアウト重視| D3a
    D3 -->|画像重視| D3b
    D3 -->|標準| D3c
```

---

## 3. エージェント役割一覧図

> **重要**: ベストプラクティスに従い、エージェントは**6個のみ**に削減しました。
> その他のタスクは**スキル（/skill-name）として実行**されます。

```mermaid
flowchart LR
    subgraph orchestrator["オーケストレーター（2個）"]
        O1[prep-orchestrator]
        O2[post-meeting-orchestrator]
    end

    subgraph agents["エージェント（4個）"]
        direction TB
        subgraph api_agents["外部API使用（コンテキスト隔離）"]
            A1[research-agent]
            A2[additional-research-agent]
        end
        subgraph io_agents["ファイルI/O + 外部API使用"]
            A3[gemini-ppt-agent]
            A4[sheet-agent]
        end
    end

    subgraph skills["スキル（24個）"]
        direction TB
        S1["requirements, strategy, minutes,<br/>flow-diagram, features, prototype,<br/>solution, proposal, ppt, overview,<br/>changelog, diff-log, decompose-terms,<br/>validate-competitor, change-detector,<br/>confirmation-list, scope-creep-detector,<br/>product-manager, ms-office-suite, etc."]
    end

    O1 --> agents
    O1 --> skills
    O2 --> agents
    O2 --> skills
```

---

## 4. 4つの判断レンズ

提案資料作成時に以下の4つの観点でレビューを行う。

```mermaid
flowchart TB
    subgraph lenses["4つの判断レンズ"]
        direction LR
        L1["レンズA<br/>正確性"]
        L2["レンズB<br/>わかりやすさ"]
        L3["レンズC<br/>用語の目的分解"]
        L4["レンズD<br/>地雷回避"]
    end

    subgraph checkA["レンズA: 正確性"]
        A1["出典と主張がズレていないか"]
        A2["断定表現に根拠があるか"]
        A3["「概算」「目安」の注釈があるか"]
    end

    subgraph checkB["レンズB: わかりやすさ"]
        B1["顧客が意思決定できる形か"]
        B2["詳細表は付録に退避か"]
        B3["Yes/Noで答えられるか"]
    end

    subgraph checkC["レンズC: 用語の目的分解"]
        C1["曖昧用語がないか"]
        C2["目的別に分解されているか"]
        C3["確認質問が用意されているか"]
    end

    subgraph checkD["レンズD: 地雷回避"]
        D1["「別途」項目が明示されているか"]
        D2["他社検証ポイントがあるか"]
        D3["スコープ定義が価格の前か"]
    end

    L1 --> checkA
    L2 --> checkB
    L3 --> checkC
    L4 --> checkD
```

### 判断レンズの活用タイミング

```mermaid
flowchart LR
    subgraph timing["活用タイミング"]
        T1[議事録作成時]
        T2[機能一覧作成時]
        T3[提案資料作成時]
        T4[顧客送付前]
    end

    T1 --> |"C, D"| L1["曖昧用語検出<br/>他社言及抽出"]
    T2 --> |"C"| L2["曖昧用語の<br/>分解結果反映"]
    T3 --> |"A, B, C, D"| L3["全レンズで<br/>最終レビュー"]
    T4 --> |"B, D"| L4["わかりやすさ<br/>地雷回避確認"]
```

### 対応スキル/エージェントと判断レンズの関係

| レンズ | 対応スキル/エージェント | チェック内容 |
|-------|----------------------|-------------|
| **A: 正確性** | /proposal | 出典と主張の整合性、断定表現の根拠 |
| **B: わかりやすさ** | /proposal, /document-ppt, /ppt, gemini-ppt-agent | 意思決定可能な形式、詳細の付録化 |
| **C: 用語の目的分解** | /decompose-terms | 曖昧用語の検出・分解、確認質問生成 |
| **D: 地雷回避** | /validate-competitor | 他社検証、「別途」項目の明示化 |

---

## 5. PPT生成詳細フロー図

> **注記**: PPT生成は3つの方式から選択できます:
> - `/document-ppt`（高品質レイアウト、PptxGenJS）
> - `gemini-ppt-agent`（画像付き、python-pptx + Gemini）
> - `/ppt` スキル（標準、python-pptxのみ）

```mermaid
flowchart TB
    subgraph input["入力"]
        I1[提案書.md]
        I2[詳細度設定]
        I3[GCP環境設定]
    end

    subgraph process["処理フロー"]
        S1[1. テンプレート読み込み]
        S2[2. 提案書分析]
        S3[3. スライド構成決定]
        S4[4. Marp形式生成]
        S5[5. 画像箇所特定]
        S6{6. GCP環境?}
        S7[7. Gemini画像生成]
        S8[8. 画像埋め込み]
        S9[9. PPTX出力 初回]
        S10[10. レイアウト検証]
        S11{調整必要?}
        S12[11. 最終出力]
    end

    subgraph output["出力"]
        O1[*_slides.md]
        O2[*.pptx]
        O3[proposal_ppt/*.png]
    end

    I1 --> S1
    I2 --> S3
    I3 --> S6

    S1 --> S2 --> S3 --> S4 --> S5 --> S6
    S6 -->|Yes| S7 --> S8 --> S9
    S6 -->|No| S9
    S9 --> S10 --> S11
    S11 -->|Yes| S4
    S11 -->|No| S12

    S12 --> O1
    S12 --> O2
    S7 --> O3
```

---

## 6. 出力ファイル対応図

```mermaid
flowchart LR
    subgraph prep_out["準備フェーズ出力"]
        PO1["*_prep.md<br/>統合レポート"]
        PO2["*_initial_meeting_resume.md<br/>初回商談レジュメ"]
    end

    subgraph analysis_out["分析フェーズ出力（新規）"]
        AO1["*_要件差分ログ.md<br/>prep出力との比較"]
        AO2["*_用語分解レポート.md<br/>曖昧用語の分解"]
        AO3["*_他社見積もり検証.md<br/>他社見積もり検証"]
    end

    subgraph post_out["商談後フェーズ出力"]
        TO1["YYYYMMDD_商談_*.md<br/>文字起こし"]
        TO2["*_商談後レポート.md<br/>社内レポート"]
        TO3["*_ご提案書.md<br/>提案資料"]
        TO4["*_ご提案書.pptx<br/>PPTスライド"]
        TO5["proposal_ppt/*.png<br/>生成画像"]
    end

    subgraph destinations["送付先"]
        D1[社内]
        D2[顧客]
    end

    PO1 --> D1
    PO2 --> D2
    AO1 --> D1
    AO2 --> D1
    AO2 --> D2
    AO3 --> D1
    AO3 --> D2
    TO1 --> D1
    TO2 --> D1
    TO3 --> D2
    TO4 --> D2
```

---

## 7. エージェントとスキル詳細一覧

> **重要**: ベストプラクティスに従い、タスクは**エージェント（6個）**と**スキル（24個）**に分類されます。

### 7.1 エージェント（6個）

| エージェント | 役割 | 入力 | 出力 | 利用ツール | 理由 |
|-------------|------|------|------|-----------|------|
| **prep-orchestrator** | 商談準備の統括 | リード情報 | 統合レポート | Task | オーケストレーター |
| **post-meeting-orchestrator** | 商談後処理の統括 | 文字起こし | レポート+提案書 | Task, AskUserQuestion | オーケストレーター |
| **research-agent** | 市場・競合リサーチ | 要件 | リサーチ結果 | WebSearch, WebFetch | 外部API + コンテキスト隔離 |
| **additional-research-agent** | 追加リサーチ | 質問事項 | 回答情報 | WebSearch, WebFetch | 外部API + コンテキスト隔離 |
| **gemini-ppt-agent** | 高品質PPT生成 | 提案書 | 画像付きPPTX | Bash, Read, Write, GCP API | ファイルI/O + 外部API |
| **sheet-agent** | スプレッドシート連携 | 各種データ | 双方向同期 | Read, Write, Glob, Bash, Google Sheets API | ファイルI/O + 外部API |

### 7.2 スキル（主要24個）

以下はスキルとして実行され、`/skill-name`で呼び出し可能です。

| スキル | 役割 | 入力 | 出力 |
|-------|------|------|------|
| **/requirements** | 要件整理 | リード情報 | 構造化要件 |
| **/strategy** | 戦略立案 | 要件+リサーチ | 商談戦略 |
| **/minutes** | 議事録要約 | 文字起こし | 議事録サマリー |
| **/diff-log** | 要件差分ログ | prep出力+文字起こし | 変更点一覧 |
| **/decompose-terms** | 用語分解 | 文字起こし | 用語分解表 |
| **/validate-competitor** | 他社見積もり検証 | 文字起こし+相場情報 | 検証レポート |
| **/flow-diagram** | 業務フロー図作成 | 議事録 | As-Is/To-Be図 |
| **/features** | 機能一覧作成 | フロー図 | MVP機能一覧 |
| **/prototype** | プロトタイプ生成 | 機能一覧 | ワイヤーフレーム |
| **/solution** | 解決策策定 | 全成果物 | 提案骨子 |
| **/proposal** | 提案資料作成 | 提案骨子 | 顧客向け提案書 |
| **/ppt** | 標準PPT生成 | 提案書 | 標準PPTX |
| **/document-ppt** | 高品質レイアウトPPT生成 | 提案書 | 高品質PPTX（PptxGenJS） |
| **/overview** | 概要管理 | - | 概要ファイル |
| **/change-detector** | 変更検出 | 議事録+機能一覧 | 変更箇所 |
| **/confirmation-list** | 確認事項リスト作成 | 変更内容 | 顧客確認リスト |
| **/scope-creep-detector** | スコープクリープ検知 | ベースライン+現在 | 追加費用項目 |
| **/changelog** | 変更履歴生成 | git履歴 | changelog |
| **/product-manager** | タスク分解 | 要件 | タスクリスト |
| **/sheet** | スプレッドシート管理 | - | 双方向同期 |
| **/ms-office-suite** | Office文書作成 | データ | Word/Excel/PPT/PDF |

その他のスキル: `/prep`, `/post-meeting`, `/gemini-ppt`, `/document-ppt` 等

---

## 8. Post-Contract スキルの詳細

> **注記**: 以下はスキルとして実行されます（Week 2 で追加）。

### 8.1 /diff-log（要件差分ログ）

```mermaid
flowchart LR
    subgraph input["入力"]
        I1[prep出力<br/>*_prep.md]
        I2[文字起こし]
        I3[議事録要約]
    end

    subgraph process["処理"]
        P1[当初要件抽出]
        P2[変更点検出]
        P3[変更種別分類]
        P4[優先度サマリー更新]
    end

    subgraph output["出力"]
        O1[要件差分ログ]
    end

    I1 --> P1
    I2 --> P2
    I3 --> P2
    P1 --> P2 --> P3 --> P4 --> O1
```

**変更種別**:
| 種別 | 説明 |
|------|------|
| 追加 | 当初要件になかった新規要件 |
| 変更 | 既存要件の内容が変わった |
| 削除 | 当初要件が不要になった |
| 優先度変更 | Must/Should/Laterの変更 |
| 明確化 | 曖昧だった要件が具体化された |
| 確認待ち | 商談で言及されたが未確定 |

### 8.2 /decompose-terms（用語分解）

```mermaid
flowchart LR
    subgraph input["入力"]
        I1[文字起こし]
        I2[曖昧用語辞書]
    end

    subgraph process["処理"]
        P1[曖昧用語検出]
        P2[用語辞書照合]
        P3[目的別分解]
        P4[確認質問生成]
    end

    subgraph output["出力"]
        O1[用語分解レポート]
        O2[確認質問リスト]
    end

    I1 --> P1
    I2 --> P2
    P1 --> P2 --> P3 --> P4
    P4 --> O1
    P4 --> O2
```

**対象の曖昧用語**:
| カテゴリ | 例 |
|---------|-----|
| 「連携」系 | SNS連携、API連携、外部システム連携、決済連携 |
| 「対応」系 | iOS/Android対応、多言語対応 |
| 「機能」系 | 予約機能、検索機能、通知機能 |

### 8.3 /validate-competitor（他社見積もり検証）

```mermaid
flowchart LR
    subgraph input["入力"]
        I1[文字起こし]
        I2[相場情報]
    end

    subgraph process["処理"]
        P1[他社情報抽出]
        P2[相場比較]
        P3[リスクフラグ特定]
        P4[確認質問生成]
    end

    subgraph output["出力"]
        O1[検証レポート]
        O2[顧客確認質問リスト]
    end

    I1 --> P1
    I2 --> P2
    P1 --> P2 --> P3 --> P4
    P4 --> O1
    P4 --> O2
```

**リスクフラグの種類**:
| レベル | 内容 |
|--------|------|
| 高リスク | 「連携だけ別途」、「全部できる」+低価格、短納期+フル機能 |
| 中リスク | PWAのみの可能性、ノーコード制限、要件定義の言及なし |

---

## 9. ユーザー選択ポイント

> **注記**: フロー図内の "ppt-agent" は `/ppt` スキル、"gemini-ppt-agent" は gemini-ppt-agent（エージェント）を指します。

```mermaid
flowchart TD
    subgraph choices["ユーザー選択"]
        C1{詳細度選択}
        C2{PPT生成?}
        C3{生成方式?}
        C4{アスペクト比<br/>4:3 or 16:9?}
        C5{GCP環境?}
    end

    C1 -->|シンプル版| D1[IT初心者向け<br/>5-8枚]
    C1 -->|標準版| D2[一般向け<br/>10-15枚]
    C1 -->|詳細版| D3[技術者向け<br/>20-25枚]

    C2 -->|Yes| C3
    C2 -->|No| E1[Markdownのみ]

    C3 -->|レイアウト重視| F0[document-ppt<br/>高品質レイアウト PPTX<br/>PptxGenJS]
    C3 -->|画像重視| C5
    C3 -->|標準| C4

    C4 -->|4:3 or 16:9| F2[ppt-agent<br/>画像なし PPTX<br/>アスペクト比指定]

    C5 -->|準備済み| F1[gemini-ppt-agent<br/>画像あり PPTX<br/>アスペクト比指定]
    C5 -->|なし| C4
    C5 -->|設定方法教えて| F3[セットアップ案内]
```

---

## 10. 機能別相場カテゴリ

スキル/エージェントが参照する相場情報のカテゴリ構造。

**重要**: この図は構造の概念を示すものです。実際の相場テーブルは各スキル定義（[validate-competitor/SKILL.md](.claude/skills/validate-competitor/SKILL.md)）に記載されており、**顧客要件に応じて該当機能を動的に抽出**します。

```mermaid
flowchart TB
    subgraph workflow["相場抽出フロー"]
        W1[顧客要件入力] --> W2[カテゴリ判定]
        W2 --> W3[該当機能抽出]
        W3 --> W4[相場提示]
    end

    subgraph categories["相場カテゴリ構造"]
        direction TB
        C1["共通機能<br/>（ほぼ全案件）"]
        C2["予約・EC系<br/>（該当時）"]
        C3["位置情報・地図系<br/>（該当時）"]
        C4["SaaS・業務システム系<br/>（該当時）"]
    end

    subgraph note["備考"]
        N1["各カテゴリには<br/>複数の機能と相場が<br/>エージェント定義に記載"]
        N2["顧客要件に応じて<br/>該当機能を動的に抽出"]
    end

    W2 --> categories
    categories --> W3
```

**カテゴリ別機能例**（実際のテーブルには50以上の機能が登録されています）:

| カテゴリ | 機能例 | 相場範囲 |
|---------|--------|---------|
| 共通機能 | ユーザー認証、SNSログイン連携、プッシュ通知、管理画面、等 | 10-150万円 |
| 予約・EC系 | 基本予約/注文機能、決済連携、在庫管理、外部システム連携、等 | 30-500万円 |
| 位置情報・地図系 | GPS機能、地図表示、現在地検索、等 | 30-150万円 |
| SaaS・業務システム系 | ダッシュボード、レポート機能、API提供、マルチテナント対応、等 | 50-300万円 |

詳細は [validate-competitor/SKILL.md](.claude/skills/validate-competitor/SKILL.md) の「機能別相場（カテゴリ別）」セクションを参照してください。

---

## 11. 外部システム連携（業種別）

**重要**: この図は業種別の連携パターンを示す概念図です。実際の連携内容と相場は、**顧客の業種・要件に応じて**エージェントが適切なパターンを選択します。

```mermaid
flowchart TB
    subgraph workflow["業種判定フロー"]
        W1[顧客業種・要件入力] --> W2[業種パターン判定]
        W2 --> W3[連携内容の具体化]
        W3 --> W4[相場提示]
    end

    subgraph industries["業種別連携パターン"]
        direction LR
        I1["宿泊業"]
        I2["小売・EC"]
        I3["飲食業"]
        I4["その他業種"]
    end

    subgraph note["備考"]
        N1["各業種パターンには<br/>複数の連携方式と相場が<br/>エージェント定義に記載"]
        N2["顧客要件に応じて<br/>該当パターンを動的に選択"]
    end

    W2 --> industries
    industries --> W3
```

**業種別連携パターン例**:

| 業種 | 連携先システム例 | 連携方式例 | 相場範囲 |
|------|----------------|-----------|---------|
| 宿泊業 | サイトコントローラー（じゃらん、楽天トラベル等） | 在庫取得のみ / 予約送信 / 双方向同期 | 30-300万円 |
| 小売・EC | 在庫管理システム、基幹システム | 在庫参照 / 受注連携 / 双方向同期 | 20-200万円 |
| 飲食業 | POSレジ、予約管理システム | メニュー取得 / 会計連携 / 予約連携 | 30-150万円 |
| その他 | 各種外部API、SaaS | データ取得（1Way） / 双方向同期 | 20-300万円 |

詳細は [decompose-terms/SKILL.md](.claude/skills/decompose-terms/SKILL.md) の「外部システム連携（業種別）」セクションを参照してください。
