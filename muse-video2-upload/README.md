# Muse Video 2 アップロード用画像（プロモ広告 Ver.A）

生成プロンプト本体: リポジトリ内の `content/deliverables/プロモ広告.md`（92行目「Muse Video 2 生成プロンプト集」）

画像を作り直す場合: 同フォルダの `regenerate_upload_images.py` を実行する（`content/` 直下の元画像からこのフォルダ構成を再生成する。Pillowが必要）。

## 使い方

Clipごとにフォルダを分けています。生成画面でそのClipのフォルダ内の画像を、ファイル名の連番順（image1, image2, ...）に添付してください。プロンプト内の `@Image1` `@Image2` ... はこの番号に対応します。

## 対応表

### clip1（フック / 10秒）— プロンプトは企画書の「Clip1」節

| タグ | ファイル | 元画像 | 備考 |
|---|---|---|---|
| @Image1 | clip1_image1_higuchi.jpg | 樋口（青年期）.jpeg | 樋口 |
| @Image2 | clip1_image2_shiratori.png | 白鳥.png | 白取（ファイル名は「白鳥」だがキャラは白取） |
| @Image3 | clip1_image3_ebisawa.jpg | 蛯沢.jpg | 蛯沢（セキュリティ） |

### clip2（ビルドアップ：予言＋館山＋覚醒 / 10秒）— プロンプトは企画書の「Clip2」節

| タグ | ファイル | 元画像 | 備考 |
|---|---|---|---|
| @Image1 | clip2_image1_higuchi.jpg | 樋口（青年期）.jpeg | 樋口 |
| @Image2 | clip2_image2_ito.png | 伊藤.png | 伊藤 |
| @Image3 | clip2_image3_mossan_present.png | もっさん（完全体） 1.png | もっさん現在 |
| @Image4 | clip2_image4_shibazaki.png | 柴崎.png | 柴崎 |
| @Image5 | clip2_image5_komatsu.png | KOMATU.png | 小松 |
| @Image6 | clip2_image6_tateyama.png | 館山.png | 館山（誘い＋病院の回想） |
| @Image7 | clip2_image7_mossan_prime.png | 猛者の梶原（もっさん）.png | 館山に誘われるもっさん |

※ 樋口の声 `@Audio1` はClip1生成後に抽出して添付します（このフォルダには未収録）。

### clip3（畳みかけ・怪物 / 10秒）— プロンプトは企画書の「Clip3」節

| タグ | ファイル | 元画像 | 備考 |
|---|---|---|---|
| @Image1 | clip3_image1_higuchi.jpg | 樋口（青年期）.jpeg | 樋口 |
| @Image2 | clip3_image2_kurita.png | 栗田（菅田将暉）.png | 栗田 |
| @Image3 | clip3_image3_ito.png | 伊藤.png | 伊藤（「怪物が来たか……」のみ） |

### clip4（タイトルカード / 4秒）

参照画像なし（フォルダなし）。

### clip5（締めボタン：ファブルニキ / 4秒）【一旦なし】— プロンプトは企画書の「Clip5」節（現行の予告編には入れない）

| タグ | ファイル | 元画像 | 備考 |
|---|---|---|---|
| @Image1 | clip5_image1_shiratori.png | 白鳥.png | 白取（背景の反応役のみ） |

※ ファブルニキ本人には参照画像がありません（笑顔の遅れという動作で指定します）。

## 加工内容

- 元画像（`quartz/content/` 直下）のバイト列をそのままコピー（再圧縮なし・解像度変更なし）
- ファイル名は `{clip}_image{番号}_{キャラ英名}.{拡張子}` に統一。拡張子は実フォーマットに合わせています（樋口と蛯沢はJPEG、それ以外PNG）
- 全14ファイルのデコード検証済み（寸法は `manifest.json` 参照）
