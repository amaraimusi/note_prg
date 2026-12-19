# キャラクターイラストの整理とWeb図鑑の更新指示書

## 保存場所

| 用途 | 保存場所 |
| --- | --- |
| 既存の元画像 | 各歌動画制作フォルダ。a046 の例は `E:/backup_kenji/mov/amaraimusi_no_utabako/a046/登場キャラクター/` |
| 選定中の画像・登録前のJSON | `E:/backup_kenji/mov/amaraimusi_no_utabako/character_database/work/` |
| 登録済みのキャラクター画像 | `E:/backup_kenji/mov/amaraimusi_no_utabako/character_database/assets/<作品コード>/登場キャラクター/` |
| 公開用に生成される画像 | `C:/Users/user/git/note_prg/character_database/images/` |
| Webページ出力先 | `C:/Users/user/git/note_prg/character_database/` |
| 更新に使うPythonプログラム | `C:/Users/user/git/cgwork/work/character_database/` |

作業中は `work/<作品コード>/` に資料を集め、登録用JSONは `work/<作品コード>.json` に置きます。既存の元画像は制作フォルダに残し、登録時に保存先へコピーします。

## 1. キャラクター画像を選ぶ

1. 制作資料と元画像を見比べ、対象キャラクターの名前・衣装・色・体形を確認します。
2. 図鑑の代表画像には、対象が一人で写り、表情と全身または衣装が分かるイラストを優先します。集合絵やシーン絵は、誰が写っているか確認できる場合に補足画像として登録します。
3. 公開可能なPNG、WebP、JPEGの画像を登録します。同じキャラクターに複数枚を初めて登録するときは、代表画像を先頭に並べます。現在のWeb生成処理は、キャラクターごとにDBの画像IDが最も小さい画像を一覧に表示します。登録済み画像の順番はJSONを並べ替えて再登録しても変わりません。
4. 同名ファイルで内容を変える場合は新しい名前を使います。画像の加工が必要な場合は、コピーを `work/<作品コード>/` で編集します。

## 2. 登録用JSONに画像パスを書く

`files[].source` は制作フォルダ全体のルートからの相対パス、`files[].archive` と `images[].image_path` はデータベース保存先ルートからの相対パスです。区切りは `/` を使います。

| JSON項目 | a046 の実例 |
| --- | --- |
| `files[].source` | `a046/登場キャラクター/黒猫のネロ.png` |
| `files[].archive` | `assets/a046/登場キャラクター/黒猫のネロ.png` |
| `images[].image_path` | `assets/a046/登場キャラクター/黒猫のネロ.png` |
| `images[].character_code` | `a046-nero` |
| `images[].image_type` | `concept` |
| `images[].caption` | 黒猫のネロ |

`work/a046/黒猫のネロ_調整版.png` に置いた画像を素材にする場合、`files[].source` は `character_database/work/a046/黒猫のネロ_調整版.png` と書きます。登録先には `assets/a046/登場キャラクター/黒猫のネロ_調整版.png` を指定します。作品サムネイルは同じ要領でコピー先を指定し、`song.thumbnail_path` にそのパスを書きます。

JSON全体の構成・入力条件は同じフォルダの `catalog_input_spec.md` と `json/a046.json` を参照してください。

## 3. Web図鑑を生成する

以下は `work/a047.json` を登録する例です。実際の登録ファイル名に置き換えます。すでにDBへ登録済みで、ページの再生成だけを行う場合は最後のコマンドを実行します。

```powershell
Set-Location -LiteralPath 'C:\Users\user\git\cgwork\work\character_database'
python catalog.py backup
python catalog.py import 'E:\backup_kenji\mov\amaraimusi_no_utabako\character_database\work\a047.json'
python catalog.py web
```

各コマンドでエラーが出た場合は、その原因を修正してから次に進みます。出力先はプログラムの `config.json` にある `web_root` で指定されています。

| 出力 | 内容 |
| --- | --- |
| `index.html` | キャラクター一覧。名前・英字名・種族で絞り込めます |
| `character-<キャラクターコード>.html` | 個別イラスト、キャラクター設定、出演作品、関係。例 `character-a046-nero.html` |
| `songs.html` | 歌動画一覧 |
| `song-<作品コード>.html` | 作品情報、世界観、歌詞、登場キャラクター、投稿リンク。例 `song-a046.html` |
| `catalog.json` | Web向け作品・キャラクター・関係データ |
| `images/`、`style.css` | ページが参照する画像とスタイル。画像名は生成処理が割り当てます |

## 4. 更新結果を確認する

- 出力先の `index.html` を開き、追加したキャラクターの名前と代表画像が表示されることを確認します。
- 一覧から個別ページを開き、画像と設定が同じキャラクターのものか確認します。出演作品と関連キャラクターのリンクも確認します。
- 歌動画一覧と作品ページを開き、サムネイル・歌詞・登場キャラクター・SNSリンクの表示を確認します。
- 内容の修正は登録用JSONまたは生成プログラムで行い、ページを再生成します。生成処理は同名の出力ファイルを更新します。公開対象から外したページや画像がある場合は、参照先を確認して出力先に残った古いファイルを整理します。
- Web生成は指定フォルダへのローカル出力までです。サイトへの公開には、サイト側の公開手順を実行します。
