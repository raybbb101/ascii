# アシュレイ・グランフォード（王国騎士）

ルミナス王国騎士団・第一隊長。正義感の強い大人の騎士。

- `index.html` 立ち絵（全身・顔アップ）とミニキャラをまとめたキャラクターシート
- `portrait-full.html.txt` / `portrait-face.html.txt` 立ち絵のカラーASCII（`<i style="color">` 付きの行）
- `mini-sprite.json` ミニキャラ4フレーム（idle, walk1, walk2, atk）。`frames[name][row][col]` が `[文字, 文字色, 背景色]` か null（透明）
- `base-*.png` ASCII化の元画像（Canvaで生成し背景を除去。`base-mini-sheet.png` はちびキャラ4ポーズ）
- `tools/` 変換・ビルド用スクリプト（`conv_knight.py src W H out`、`mini_conv2.py`、`build.py`）
