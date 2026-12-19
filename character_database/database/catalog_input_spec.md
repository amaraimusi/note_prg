# 歌動画・キャラクター統合データベース 入力仕様書

対象は `catalog.sqlite3` の基本6テーブルです。1作品につき1つのUTF-8の登録用JSONを作成し、`catalog.py import` で登録します。実例はデータベースと同じフォルダ内の `json/a046.json` にあります。

## 記入の基本

- 制作資料にある正式名称・設定・歌詞を優先します。歌詞は表記、改行、繰り返しを保持します。紹介文とあらすじは資料から要約できます。
- 任意の未確認項目は省略するか、値に `null` を使います。件数ゼロのリストは `[]` にします。必須の文字列には意味のある値を入れます。
- 再登録時、省略した作品・キャラクターの任意列は既存値が維持されます。明示した `null` はその列を空にします。出演の役割、画像のキャプション、関係の説明は省略すると再登録時に空になります。
- 作品コードとキャラクターコードは固定IDとして扱います。新規キャラクターのコードは初出作品コードと英小文字名をつないだ形式を推奨します。同名の別人には別コードを使い、ゲスト出演には既存コードを使います。
- ファイルのパスにはルートからの相対パスを使い、区切りは `/` にそろえます。制作メモや内部用情報は元資料に残し、Webに掲載する作品紹介やキャラクター設定には公開可能な内容を入れます。

## 1. songs — 歌動画情報

| 列 | 型・入力 | 内容と例 |
| --- | --- | --- |
| id | INTEGER・自動 | 内部主キー |
| song_code | TEXT・必須 | 作品番号。重複不可。例 `a046` |
| title | TEXT・必須 | 正式タイトル。例「猫カーニャ」 |
| subtitle | TEXT・任意 | 正式サブタイトル。例「ニャーニャー響く真夜中のサンバ」 |
| title_en | TEXT・任意 | 確定した英語タイトル |
| series_name | TEXT・任意 | 所属シリーズの正式名 |
| genre | TEXT・任意 | 音楽ジャンル。例「サンバ」 |
| language | TEXT・任意 | 歌詞の言語。例 `ja`。複数言語なら `ja, en` のように記入 |
| duration_sec | INTEGER・任意 | 曲の長さ。実測して整数秒に四捨五入。a046は `94` |
| theme | TEXT・任意 | 歌の題材を短く要約。例「猫たちが好きなように踊る真夜中のカーニバル」 |
| lyrics | TEXT・任意 | 原文の歌詞。JSONの文字列で改行は `\n` |
| lyrics_translation | TEXT・任意 | 確認済みの訳詞。複数入れる場合は言語名の見出しを付ける |
| worldview | TEXT・任意 | 作品世界の特徴、雰囲気、登場者の共通設定 |
| story | TEXT・任意 | 作品内で起きる出来事を時系列で要約 |
| setting_location | TEXT・任意 | 物語の場所。例「ブラジルの港町を思わせる南国の街」 |
| setting_period | TEXT・任意 | 時代設定。夜など一日の時間帯は世界観やあらすじに記入 |
| description | TEXT・任意 | 一般読者向けの作品紹介文 |
| source_path | TEXT・任意 | 保存先ルートから元資料への相対パス。例 `assets/a046/a046README.txt` |
| thumbnail_path | TEXT・任意 | 保存先ルートから公開用代表画像への相対パス。例 `assets/a046/サムネイル.png` |

## 2. characters — キャラクター情報

| 列 | 型・入力 | 内容と例 |
| --- | --- | --- |
| id | INTEGER・自動 | 内部主キー |
| character_code | TEXT・必須 | キャラクターの固定コード。重複不可。例 `a046-nero` |
| name | TEXT・必須 | 正式な表示名。例「ネロ」 |
| name_en | TEXT・任意 | 確認済みのローマ字・英語表記。例 `Nero` |
| species | TEXT・任意 | 種族や資料上の分類。例「黒猫」 |
| gender | TEXT・任意 | 資料に明記された性別。例「オス」 |
| appearance | TEXT・任意 | 毛色、体形、瞳、衣装、小物など、絵で再現に必要な特徴 |
| personality | TEXT・任意 | 気質、価値観、好み。例「自由奔放で陽気」 |
| skills | TEXT・任意 | 特技や能力。例「華麗なサンバステップ」 |
| behavior | TEXT・任意 | よく取る行動や動作。例「両手を大きく広げて踊る」 |
| colors | TEXT・任意 | 資料上のイメージカラー。例「黒、緑、黄、赤」 |

## 3. song_characters — 出演情報

| 列 | 型・入力 | 内容と例 |
| --- | --- | --- |
| song_id | INTEGER・自動 | 作品を参照。JSONの `song.song_code` から決まる |
| character_id | INTEGER・自動 | キャラクターを参照。JSONの `characters[].character_code` から決まる |
| role | TEXT・任意 | その作品内での役割。例「メインダンサー」「ゲスト出演」 |
| sort_order | INTEGER・自動 | JSONの `characters` 配列の順番。先頭は0。直接SQLで指定しない場合の既定値は0 |

1作品と1キャラクターにつき1行です。登録用JSONでは各 `characters` 要素に `role` を添えます。既存キャラクターの出演を追加する場合は、既存のコードと正式な `name` を記入し、変更する設定項目だけを加えます。

## 4. character_images — キャラクター画像

| 列 | 型・入力 | 内容と例 |
| --- | --- | --- |
| id | INTEGER・自動 | 内部主キー |
| song_id | INTEGER・自動 | 画像の出典作品 |
| character_id | INTEGER・必須の参照 | JSONでは `character_code` で指定。例 `a046-nero` |
| image_path | TEXT・必須 | 保存先ルートからの相対パス。例 `assets/a046/登場キャラクター/黒猫のネロ.png` |
| image_type | TEXT・必須 | 分類。登録済みの例は `concept`。用途に応じて `portrait`、`scene` などに統一できる |
| caption | TEXT・任意 | 画像の短い説明。例「黒猫のネロ」 |

公開用画像には PNG、WebP、JPEG を使います。作品・キャラクター・パスの組み合わせは一意です。現在の図鑑では、そのキャラクターについて最初に登録された画像が一覧の代表画像になります。

## 5. song_links — 投稿リンク

| 列 | 型・入力 | 内容と例 |
| --- | --- | --- |
| id | INTEGER・自動 | 内部主キー |
| song_id | INTEGER・自動 | リンクが属する作品 |
| platform | TEXT・必須 | サービス名。例 `YouTube`、`TikTok`、`Instagram` |
| url | TEXT・必須 | 作品の投稿・動画ページの完全なHTTP(S) URL。例 `https://youtu.be/HD1MerNlt9w` |

同じ作品とURLの組み合わせは1行です。資料に記載されたURLを使い、アカウントのトップURLと区別します。

## 6. character_relations — キャラクターの関係

| 列 | 型・入力 | 内容と例 |
| --- | --- | --- |
| id | INTEGER・自動 | 内部主キー |
| song_id | INTEGER・自動 | 関係の根拠となる作品 |
| from_character_id | INTEGER・必須の参照 | JSONでは `source` にキャラクターコードを記入 |
| to_character_id | INTEGER・必須の参照 | JSONでは `target` にキャラクターコードを記入 |
| relation_type | TEXT・必須 | 関係の種類。例「仲間」「師匠」「弟子」 |
| description | TEXT・任意 | 関係の具体的な説明。例「同じ港町に暮らし、夜に集まって踊る野良猫の仲間」 |
| symmetric | INTEGER・任意 | DBでは対称なら1、方向ありなら0。JSONでは `true` / `false`。省略時は `false` |

対称関係は1組につき1件で、登録時に内部ID順へ統一されます。方向がある場合は「source は target の relation_type」と読める順序で書きます。例えば「AはBの師匠」は `source: A`、`target: B`、`relation_type: 師匠`。同一キャラクター同士の関係は登録できません。

## 登録用JSONの構成

| キー | 形式 | 入力内容 |
| --- | --- | --- |
| song | オブジェクト・必須 | 作品1件。内部IDを省いた songs の項目 |
| characters | 配列・必須 | 出演者。内部IDを省いた characters の項目と、作品ごとの `role` |
| images | 配列・必須 | `character_code`、`image_path`、`image_type`、任意で `caption` |
| links | 配列・必須 | `platform`、`url` |
| relations | 配列・必須 | `source`、`target`、`relation_type`、任意で `description`、`symmetric` |
| files | 配列・任意 | 素材を保存先へコピーする指定。各行に `source` と `archive` |

画像・関係で参照するキャラクターは同じJSONの `characters` に含めます。 `files[].source` は制作フォルダのルートからの相対パス（例 `a046/サムネイル.png`）、`files[].archive` は保存先ルートからの相対パス（例 `assets/a046/サムネイル.png`）です。未保存の原資料・画像は `files` に追加し、作品や画像の参照欄にはコピー先のパスを記入します。既存ファイルを別の内容に差し替える場合は、新しいファイル名を使います。

動作確認には `json/a046.json` の実例を参照してください。登録用JSONから出演、画像、リンク、関係の行を取り除いて再登録しても、既存の行は削除されません。

## 登録と確認

作業フォルダ `C:/Users/user/git/cgwork/work/character_database` で実行します。以下の `a047.json` は登録ファイル名の例です。

```powershell
python catalog.py backup
python catalog.py import a047.json
python catalog.py web
```

登録後は作品名、出演、キャラクター画像、関係、投稿URLを図鑑と歌動画ページで確認します。曲尺には秒数が入り、公開ページの画像は開けることを確認します。
