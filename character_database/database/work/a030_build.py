from pathlib import Path
import sqlite3,json,shutil,re
p=Path('E:/backup_kenji/mov/amaraimusi_no_utabako/a030')
root=Path('C:/Users/user/git/note_prg/character_database/database')
work=root/'work'/'a030';work.mkdir(parents=True,exist_ok=True)
t=(p/'a030text.txt').read_text(encoding='utf-8-sig').splitlines()
def L(a,b):return '\n'.join(t[a-1:b]).strip()
def C(a,b):return '\n'.join(x for x in t[a-1:b] if not x.startswith('【')).strip()
song=dict(song_code='a030',title='石の下の青春',subtitle='UNDER ROCKS アンダーロックス ～石の下の虫たちの軽音楽部～',title_en='Youth Under the Rocks ～UNDER ROCKS: The Little Rock Band Beneath the Stones～',genre='青春ロック / ギターロック / ポップロック / 昆虫ファンタジー',language='ja, en',duration_sec=273,theme='自分らしく生きること、友情、劣等感を乗り越えて進む勇気、音楽を通した自己表現',lyrics=L(2117,len(t)),worldview=L(62,103),story='石の下高校の軽音楽部でボーカルを担当する蒼は、内気で自信がなく、他人の言葉や周囲との比較に悩む。放課後、トガ、モク、ネル、ジンと音を重ねるうちに、それぞれの違いを受け入れ、昨日の自分より一歩前に進む勇気を見いだす。まぶしい外の世界への恐れがあっても、自分の足で進みたいと歌う。5人は石の下から自分たちの音楽を響かせる。',setting_location='山の中の大きな石の下にある町、石の下高校、軽音楽部室、石の隙間と地上の世界',description='石の下にも、青春はある。ダンゴムシの蒼、トビズムカデのトガ、ナメクジのモク、ハサミムシのネル、サソリのジンが結成した高校生ロックバンドUNDER ROCKS。悩みや不器用さを抱えながら、仲間と音を重ね、自分で選んだ道を歩もうとする5人の青春を描く。',source_path='assets/a030/a030text.txt',thumbnail_path='assets/a030/a030_thumbnail.png')
def char(code,name,en,species,role,app,person,skill,behavior,gender=None):
 d=dict(character_code=code,name=name,name_en=en,species=species,role=role,appearance=C(*app),personality=C(*person),skills=C(*skill),behavior=C(*behavior))
 if gender:d['gender']=gender
 return d
chars=[char('a030-ao','蒼（あお）','Ao','ダンゴムシ','主人公 / Vocal / 高校1年生',(364,382),(385,407),(442,452),(430,439),'男性'),dict(character_code='a020-toga',name='トガ',role='Guitar / 高校2年生'),char('a030-moku','モク','Moku','ナメクジ','Bass / 高校1年生',(691,715),(718,738),(741,753),(771,780)),char('a030-neru','ネル','Neru','ハサミムシ','Keyboard / 高校2年生',(841,855),(858,874),(877,889),(892,900)),char('a030-jin','ジン','Jin','サソリ','Drums / 高校3年生',(963,979),(982,1003),(1006,1020),(1023,1031),'男性'),dict(character_code='a030-sky-wings',name='SKY WINGS（スカイウィングス）',name_en='SKY WINGS',species='昆虫のバンド（オオクワガタ、モルフォチョウ、タマムシ、トノサマバッタ）',role='ライバルバンド / ポスター・会話で言及',appearance='華やかな外見の4種の昆虫による人気バンド。個々の詳細は今後の作品で設定予定。',skills='高い演奏技術')]
db=sqlite3.connect(root/'catalog.sqlite3');db.row_factory=sqlite3.Row
old=db.execute("select * from characters where character_code='a020-toga'").fetchone()
for field,extra in [('personality',C(586,602)),('skills',C(605,617)),('behavior',C(620,628))]:
 chars[1][field]=(old[field] or '').split('\n\n【石の下の青春：軽音楽部】')[0]+'\n\n【石の下の青春：軽音楽部】\n'+extra
db.close()
files=[];images=[]
def add(src,arc):
 files.append(dict(source='a030/'+src,archive='assets/a030/'+arc))
 dest=work/src;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p/src,dest)
add('a030text.txt','a030text.txt')
add('b251d865-1c56-4245-a5be-f13d6ac3abe5.png','a030_thumbnail.png')
folder=p/'登場キャラクター'
for i,prefix in enumerate(['ダンゴムシ','トビズムカデ','ナメクジ','ハサミムシ','サソリ','SkyWings']):
 f=next(folder.glob(prefix+'*.png'));rel='登場キャラクター/'+f.name;add(rel,rel)
 images.append(dict(character_code=chars[i]['character_code'],image_path='assets/a030/'+rel,image_type='scene' if i==5 else 'concept',caption=chars[i]['name']+(' ライブポスター' if i==5 else ' キャラクターデザイン')))
pairs=[(0,1,1084,1098),(0,2,1101,1111),(0,3,1114,1122),(0,4,1125,1135),(1,3,1138,1148),(1,2,1151,1161),(2,4,1164,1172)]
relations=[dict(source=chars[a]['character_code'],target=chars[b]['character_code'],relation_type='バンド仲間',description=L(s,e),symmetric=True) for a,b,s,e in pairs]
for a,b in [(1,4),(2,3),(3,4)]:
 relations.append(dict(source=chars[a]['character_code'],target=chars[b]['character_code'],relation_type='バンド仲間',description='石の下高校軽音楽部のUNDER ROCKSメンバー。',symmetric=True))
for a in range(5):
 relations.append(dict(source=chars[a]['character_code'],target=chars[5]['character_code'],relation_type='ライバルバンド',description='地上で活躍する人気バンド。憧れとライバル意識を抱く存在。',symmetric=False))
assert song['lyrics'].startswith('暗くたって') and song['lyrics'].endswith('青春はある'),repr(song['lyrics'][:80])
(root/'work'/'a030.json').write_text(json.dumps(dict(song=song,characters=chars,images=images,relations=relations,links=[],files=files),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('manifest',len(chars),len(images),len(relations))
for f in p.rglob('*'):
 if f.suffix.lower() in {'.txt','.md','.url','.srt'}:
  try:
   urls=re.findall(r'https?://[^\s<>"]+',f.read_text(encoding='utf-8-sig'))
   if urls:print(f.name,urls[:4])
  except UnicodeError:pass

