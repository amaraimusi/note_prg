# キャラクターデータベース

歌動画の作品、登場キャラクター、キャラクターイラスト、出演関係、SNS投稿先などを一元管理するデータベースです。歌動画制作時のキャラクター設定・参考イラストの検索や、Web図鑑の生成に利用します。

## 1. 保存場所とフォルダ構成

データベースの保存先ルート（以下、DBルート）:

```text
E:\backup_kenji\mov\amaraimusi_no_utabako\character_database\
```

```text
character_database/
├─ README.md                         本書
├─ catalog.sqlite3                   統合データベース本体
├─ catalog_input_spec.md             DB・登録用JSONの入力仕様書
├─ character_images_web_guide.md      画像整理・Web図鑑更新の手順
├─ データ入力プロンプト.md             AIによる登録データ作成の指示書
├─ assets/                           登録済み素材の保管場所
│  ├─ a002/
│  ├─ a003/
│  ├─ ...                           作品コード単位
│  ├─ a060/
│  │  ├─ a060text.txt
│  │  ├─ a060_thumbnail.webp
│  │  └─ 登場キャラクター/
│  │     └─ リーノ.png
│  └─ a061/
│     ├─ a061text.txt
│     ├─ a061_thumbnail.webp
│     └─ 登場キャラクター/
│        ├─ Bart.png
│        ├─ Mill.png
│        ├─ Otto.png
│        └─ コンセプトイラスト1.png など
├─ json/                             登録時に保管された作品別JSON
│  ├─ a002.json
│  ├─ ...
│  └─ a061.json
├─ work/                             登録用JSON・選定中の資料・加工画像
│  ├─ a061.json
│  └─ a061/                         作業素材（作品により有無・構成が異なる）
└─ backups/                          catalog.sqlite3 のスナップショット
   └─ YYYYMMDD-HHMMSS-ffffff.sqlite3
```

| 場所 | 内容・用途 |
| --- | --- |
| catalog.sqlite3 | 正式な登録情報。作品とキャラクターの検索は原則このDBから行う。 |
| assets/ | 登録済みの画像・作品設定資料・サムネイル等の実ファイル。作品コード別に保管。作品によって字幕やシーン資料も含む。 |
| json/ | 登録用JSONの保存版。登録内容の確認、修正、再登録時の参考に使用。 |
| work/ | 作業領域。登録前後のJSON、コピーした元資料、選定・加工中のイラスト等。ここにあるだけではDB登録済みとは限らない。 |
| backups/ | 登録前などに作ったSQLiteのバックアップ。画像ファイルは含まない。 |

## 2. catalog.sqlite3 の構造

SQLite形式のデータベースです。画像そのものはDB内に格納せず、画像ファイルへの相対パスを記録します。内部結合には整数の主キー・外部キーを使用し、作品コード・キャラクターコードは固定の識別子として扱います。

### テーブル一覧

| テーブル | 内容 | 主なカラム |
| --- | --- | --- |
| songs | 歌動画・作品情報 | id, song_code, title, subtitle, title_en, series_name, genre, language, duration_sec, theme, lyrics, lyrics_translation, worldview, story, setting_location, setting_period, description, source_path, thumbnail_path |
| characters | キャラクター基本設定 | id, character_code, name, name_en, species, gender, appearance, personality, skills, behavior, colors |
| song_characters | 作品ごとの出演キャラクター・役割 | song_id, character_id, role, sort_order |
| character_images | キャラクターイラストの登録情報 | id, song_id, character_id, image_path, image_type, caption |
| song_links | 作品のSNS・動画投稿URL | id, song_id, platform, url |
| character_relations | キャラクター間の関係 | id, song_id, from_character_id, to_character_id, relation_type, description, symmetric |

### テーブル間の関係

```text
songs ──< song_characters >── characters
songs ──< character_images >── characters
songs ──< song_links
songs ──< character_relations >── characters（関係元・関係先）
```

- songs.song_code：例 a060。作品を一意に識別する。
- characters.character_code：例 a060-lino。キャラクターを一意に識別する。同一キャラクターが別の作品に出演しても既存コードを使用する。
- song_characters：作品とキャラクターの多対多の中間テーブル。role は作品ごとの役割、sort_order は出演順。
- character_images：画像の出典作品と対象キャラクターを結び付ける。同じ画像が複数のキャラクターに登録される場合もある。
- character_relations：関係の根拠となる作品、関係元・先を記録する。symmetric=1 は対称関係、0 は方向のある関係。
- 詳細な列の入力条件は [catalog_input_spec.md](catalog_input_spec.md) を参照。

## 3. キャラクターイラストの保存場所（重要）

### 登録済みイラスト

```text
<DBルート>/assets/<作品コード>/登場キャラクター/<画像ファイル名>
```

具体例：

| 作品 | キャラクター | DBルートからの相対パス |
| --- | --- | --- |
| a060 山の向こう | リーノ | assets/a060/登場キャラクター/リーノ.png |
| a061 そんな猫で私はありたい | バルト | assets/a061/登場キャラクター/Bart.png |
| a061 そんな猫で私はありたい | ミル | assets/a061/登場キャラクター/Mill.png |
| a061 そんな猫で私はありたい | オットー | assets/a061/登場キャラクター/Otto.png |

上記は実際にDBに登録されているパスです。作品の素材フォルダにあるイラストがすべてキャラクター画像として登録されているとは限らないため、個別キャラクターの画像を特定する際は、character_images.image_path を参照してください。

例：リーノの画像の絶対パス

```text
E:\backup_kenji\mov\amaraimusi_no_utabako\character_database\assets\a060\登場キャラクター\リーノ.png
```

### 画像関連の保存場所の区別

| 用途 | 保存場所 |
| --- | --- |
| 制作時の元画像 | E:/backup_kenji/mov/amaraimusi_no_utabako/<作品コード>/登場キャラクター/ など |
| 選定・加工中の画像 | <DBルート>/work/<作品コード>/ など |
| DB登録済みの画像 | <DBルート>/assets/<作品コード>/登場キャラクター/ |
| Web公開用の生成画像 | C:/Users/user/git/note_prg/character_database/images/ |

制作元の画像は制作フォルダに残し、登録時に必要な画像を assets にコピーします。DBと assets はセットで管理し、登録済み素材を移動・改名する場合は参照パスの変更も必要です。

### パスの解決

- character_images.image_path：キャラクターイラストへのパス
- songs.thumbnail_path：作品の代表サムネイルへのパス
- songs.source_path：作品の元設定・歌詞等の資料へのパス

すべてDBルートからの相対パスとして解決します。区切り文字は `/` を使用します。

## 4. DBからの調べ方

SQLite対応のツール、または Python 3.9 の標準ライブラリ sqlite3 で参照できます。閲覧・検索時は読み取り専用で開くことを推奨します。

### キャラクター名・種族・外見を検索する

```sql
SELECT character_code, name, species, appearance
FROM characters
WHERE name LIKE '%リーノ%';
```

### キャラクターのイラストを調べる

```sql
SELECT c.character_code, c.name, s.song_code,
       i.image_type, i.image_path, i.caption
FROM character_images AS i
JOIN characters AS c ON c.id = i.character_id
JOIN songs AS s ON s.id = i.song_id
WHERE c.name LIKE '%バルト%'
ORDER BY i.id;
```

取得した image_path をDBルートに結合すれば、実際の画像ファイルを開けます。ゲスト出演キャラクターの場合も、画像の出典作品は songs との結合によって確認できます。

### 作品の登場キャラクターを調べる

```sql
SELECT s.song_code, s.title, c.character_code, c.name, sc.role
FROM song_characters AS sc
JOIN songs AS s ON s.id = sc.song_id
JOIN characters AS c ON c.id = sc.character_id
WHERE s.song_code = 'a061'
ORDER BY sc.sort_order, c.id;
```

### Pythonから画像ファイルを取得する例

```python
from pathlib import Path
import sqlite3

root = Path(r"E:\backup_kenji\mov\amaraimusi_no_utabako\character_database")
db = sqlite3.connect((root / "catalog.sqlite3").as_uri() + "?mode=ro",
                     uri=True)
try:
    rows = db.execute("""
        SELECT c.name, i.image_path
        FROM character_images i
        JOIN characters c ON c.id = i.character_id
        WHERE c.character_code = ?
        ORDER BY i.id
    """, ("a060-lino",))
    for name, relative_path in rows:
        path = root / relative_path
        print(name, path, path.is_file())
finally:
    db.close()
```

## 5. 新しい作品・キャラクターの登録

登録・バックアップ・Web生成プログラムは、DBルートとは別のフォルダにあります。

```text
C:\Users\user\git\cgwork\work\character_database\
├─ catalog.py      登録・バックアップ・Web生成の実行入口
├─ export_web.py   Web出力処理
├─ schema.sql      DBスキーマ
├─ config.json     保存先・元素材・Web出力先の設定
└─ README.md       プログラム側の説明
```

Python 3.9 と標準ライブラリを使用します。

1. 作品の制作資料・キャラクター設定・画像を確認する。
2. 必要に応じて work/<作品コード>/ に作業素材をコピーする。
3. work/<作品コード>.json にUTF-8の登録用JSONを作る。
4. バックアップを作成し、catalog.py import で登録する。
5. DBと画像を確認し、必要に応じてWeb図鑑を再生成する。

登録用JSONの主要キー：

| キー | 内容 |
| --- | --- |
| song | 作品情報 |
| characters | キャラクター設定・出演時の役割 |
| images | キャラクターコード・画像の相対パス・分類など |
| links | SNS・動画投稿URL |
| relations | キャラクター間の関係 |
| files | 元ファイルから assets へのコピー指定 |

files[].source は制作ルート（amaraimusi_no_utabako）基準、files[].archive と images[].image_path はDBルート基準です。記入例は [json/a046.json](json/a046.json)、詳細は [catalog_input_spec.md](catalog_input_spec.md) を参照してください。

PowerShellでの登録例（a047は例示用コード）：

```powershell
Set-Location -LiteralPath 'C:\Users\user\git\cgwork\work\character_database'
python catalog.py backup
python catalog.py import 'E:\backup_kenji\mov\amaraimusi_no_utabako\character_database\work\a047.json'
python catalog.py web
```

各コマンドでエラーが出た場合は原因を解消してから次に進みます。再登録は同一キーの行を更新しますが、JSONから省いた出演・画像・関係・リンクはDBから自動削除されません。画像差し替え時には新しいファイル名を使用してください。同じキャラクターの代表画像は現行のWeb生成処理では画像IDが最小のものです。

## 6. Web図鑑の出力先

```text
C:\Users\user\git\note_prg\character_database\
├─ index.html                    キャラクター一覧
├─ character-<character_code>.html キャラクター詳細
├─ songs.html                    歌動画一覧
├─ song-<song_code>.html           歌動画詳細
├─ catalog.json                   Web向けデータ
├─ images/                        Web向け生成画像
└─ style.css                      スタイル
```

catalog.py web で再生成します。公開用画像のファイル名は生成処理が割り当てるため、制作時の正式な画像ファイルを探す際は assets とDBのパスを参照してください。Web生成はローカル出力までで、サイトへの公開は別途行います。

詳細は [character_images_web_guide.md](character_images_web_guide.md) を参照。

## 7. バックアップと注意点

- catalog.py backup で backups/ にSQLiteのスナップショットが保存されます。
- DBだけをバックアップしてもイラストや制作資料は復元できません。全体の保全には catalog.sqlite3、assets/、json/ をセットで保存してください。
- work/ にのみ存在する未登録素材や登録用JSONも必要に応じて保存してください。
- 登録済みパスとファイル名は同期して管理してください。

## 8. 現在の登録状況（2026年12月17日確認）

| 内容 | 件数 |
| --- | ---: |
| 作品（songs） | 10 |
| キャラクター（characters） | 43 |
| 出演情報（song_characters） | 47 |
| 画像登録（character_images） | 55 |
| 投稿リンク（song_links） | 21 |
| 関係情報（character_relations） | 37 |

登録作品：a002 嵐を越えて、a003 機械仕掛けの猫、a005 南の大王ダイオウイカ、a006 深淵の洞窟、a007 Tap Tap Rain、a009 干潟へおいでよ、a011 クラブ・クラブ・クラブ、a046 猫カーニャ、a060 山の向こう、a061 そんな猫で私はありたい。

確認時点で登録済みの画像パス55件はいずれも実ファイルが存在し、すべて assets/<作品コード>/登場キャラクター/ 配下でした。SQLiteの quick_check は ok、foreign_key_check に違反はありませんでした。画像件数は登録行数であり、固有画像ファイル数とは異なる場合があります。最新の登録状況は catalog.sqlite3 を再確認してください。
