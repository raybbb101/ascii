# ガレス・グランフォード（騎士団長）

ルミナス王国騎士団・団長。アシュレイの父。54歳。大剣「グランヴェイル」を使う。

- `index.html` 立ち絵（全身・顔アップ）とミニキャラをまとめたキャラクターシート
- `portrait-full.html.txt` / `portrait-face.html.txt` 立ち絵のカラーASCII
- `mini-sprite.json` ミニキャラ8フレーム（idle, atk, walkA-D, c2, c4）。`frames[name][row][col]` が `[文字, 文字色, 背景色]` か null
  - 歩きは 右足→そろう→左足→そろう、大剣は背中に背負う
  - 通常攻撃は atk（叩きつけ）、連続攻撃は c2斬り上げ→atk叩きつけ→c4突き
- `base-*.png` ASCII化の元画像（Canvaで生成し背景を除去）
- `tools/` 変換・ビルド用スクリプト（背景ステージは `../01-knight-ashley/stage-corridor.json` と同じ）
