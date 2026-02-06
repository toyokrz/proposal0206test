# 技術構成シート（TechStack）列定義

## シート構成

システムの技術スタックを管理するシートです。

## 列定義

| 列 | 列名 | 説明 | 必須 | データ型 | 例 |
|----|------|------|------|----------|-----|
| A | カテゴリ | 技術の大分類 | 必須 | 選択肢 | フロントエンド |
| B | 項目 | 具体的な技術領域 | 必須 | テキスト | UIフレームワーク |
| C | 技術/サービス | 採用技術名 | 必須 | テキスト | Next.js |
| D | 理由 | 採用理由 | 任意 | テキスト | SSR対応、Vercel連携 |
| E | 備考 | 補足情報 | 任意 | テキスト | v14以降を使用 |

## 選択肢の値

### カテゴリ（A列）
- `フロントエンド` - UI/UXに関する技術
- `バックエンド` - サーバーサイド技術
- `データベース` - データ永続化
- `インフラ` - ホスティング・デプロイ
- `認証` - 認証・認可
- `外部連携` - 外部API・サービス
- `開発ツール` - 開発支援ツール
- `監視・運用` - 監視・ログ収集
- `セキュリティ` - セキュリティ関連
- `テスト` - テスト関連

## ヘッダー行

```
A1: カテゴリ
B1: 項目
C1: 技術/サービス
D1: 理由
E1: 備考
```

## gogcliコマンド例

### 読み取り
```bash
gog sheets get <spreadsheetId> '技術構成!A:E' --json
```

### ヘッダー行設定
```bash
gog sheets update <spreadsheetId> '技術構成!A1' 'カテゴリ|項目|技術/サービス|理由|備考'
```

### データ行追加
```bash
gog sheets append <spreadsheetId> '技術構成!A:E' 'フロントエンド|UIフレームワーク|Next.js|SSR対応、Vercel連携|v14以降を使用'
```

## 標準的な技術スタック例

### カテゴリ別項目一覧

#### フロントエンド
| 項目 | 候補技術 |
|------|----------|
| UIフレームワーク | Next.js, Remix, Nuxt.js |
| UIライブラリ | shadcn/ui, MUI, Chakra UI |
| 状態管理 | Zustand, Jotai, Redux Toolkit |
| スタイリング | Tailwind CSS, CSS Modules |

#### バックエンド
| 項目 | 候補技術 |
|------|----------|
| 言語 | TypeScript, Python, Go |
| フレームワーク | Hono, Express, FastAPI |
| API仕様 | OpenAPI, GraphQL |

#### データベース
| 項目 | 候補技術 |
|------|----------|
| RDBMS | PostgreSQL, MySQL |
| ORM | Prisma, Drizzle |

#### インフラ
| 項目 | 候補技術 |
|------|----------|
| ホスティング | Vercel, AWS, GCP |
| CI/CD | GitHub Actions |
