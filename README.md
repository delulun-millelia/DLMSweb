# DLMSweb 掲示板

Flask + HTML/CSS/JS によるシンプルな掲示板サイトです。

## セットアップ

### 1. リポジトリをクローン

```bash
git clone https://github.com/<your-username>/DLMSweb.git
cd DLMSweb
```

### 2. 仮想環境を作成・有効化

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac / Linux
source venv/bin/activate
```

### 3. パッケージをインストール

```bash
pip install -r requirements.txt
```

### 4. サーバーを起動

```bash
python app.py
```

ブラウザで http://localhost:5000 を開く。

## ディレクトリ構成

```
DLMSweb/
├── app.py              # Flask アプリ本体
├── requirements.txt    # 依存パッケージ
├── .gitignore
├── README.md
├── data/
│   └── posts.json      # 投稿データ（JSON）
├── static/
│   ├── css/style.css   # スタイル
│   └── js/main.js      # フロントエンド JS
└── templates/
    └── index.html      # HTML テンプレート
```

## 開発の流れ

1. `main` ブランチから作業ブランチを切る
2. 変更を加えてコミット
3. GitHub にプッシュしてプルリクエストを作成
4. レビュー後に `main` にマージ
