# アシュレイ・グランフォード（王国騎士）

ルミナス王国騎士団・第一隊長。正義感の強い大人の騎士。

- `index.html` 立ち絵（全身・顔アップ）とミニキャラをまとめたキャラクターシート
- `portrait-full.html.txt` / `portrait-face.html.txt` 立ち絵のカラーASCII（`<i style="color">` 付きの行）
- `mini-sprite.json` ミニキャラのフレーム（idle1/2, walk1/2, atk1/2）。各行は [文字, 色キー]、`palette` が色キー → [文字色, 背景色]
- `base-*.png` ASCII化の元画像（Canvaで生成し背景を除去）
- `tools/` 変換・ビルド用スクリプト（`conv_knight.py src W H out`、`sprite.py`、`build.py`）
