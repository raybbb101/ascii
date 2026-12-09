# アシュレイ・グランフォード（王国騎士）

ルミナス王国騎士団・第一隊長。正義感の強い大人の騎士。

- `index.html` 立ち絵（全身・顔アップ）とミニキャラをまとめたキャラクターシート
- `portrait-full.html.txt` / `portrait-face.html.txt` 立ち絵のカラーASCII（`<i style="color">` 付きの行）
- `mini-sprite.json` ミニキャラ10フレーム（idle, walkA-D, atk, c1-c4）。歩きは 右足踏み出し→そろう→左足踏み出し→そろう、剣は右肩にかつぎ、左腕を軽く振る。c1-c4は連続攻撃（横なぎ・斬り上げ・縦斬り・突き）。`frames[name][row][col]` が `[文字, 文字色, 背景色]` か null（透明）
- `stage-corridor.json` 回廊ステージ背景のASCII（300×82、`chars` と色パレット `pal`/`idx`、松明のマスク `hot`）
- `base-*.png` ASCII化の元画像（Canvaで生成し背景を除去。`base-mini-sheet.png` はちびキャラ4ポーズ）
- `tools/` 変換・ビルド用スクリプト（`conv_knight.py src W H out`、`mini_conv5.py`、`bg_conv.py`、`build.py`）
- `previous/v3/` ひとつ前の版（顔の調整・歩き直し前）
