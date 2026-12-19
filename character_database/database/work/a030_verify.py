from pathlib import Path
import sqlite3,json
from html.parser import HTMLParser
from PIL import Image
root=Path('C:/Users/user/git/note_prg/character_database');db=sqlite3.connect(root/'database/catalog.sqlite3');db.row_factory=sqlite3.Row
s=db.execute("select * from songs where song_code='a030'").fetchone()
print('song',s['song_code'],s['title'],s['duration_sec'])
print('worldview',s['worldview'][:150])
print('integrity',db.execute('pragma integrity_check').fetchone()[0],'fk errors',len(db.execute('pragma foreign_key_check').fetchall()))
print('cast', [tuple(x) for x in db.execute('select c.character_code,c.name,sc.role from song_characters sc join characters c on c.id=sc.character_id where sc.song_id=? order by sc.sort_order',(s['id'],))])
for table in ['character_images','character_relations','song_links']:
 print(table,db.execute(f'select count(*) from {table} where song_id=?',(s['id'],)).fetchone()[0])
print('toga appearances',db.execute("select count(*) from song_characters sc join characters c on c.id=sc.character_id where c.character_code='a020-toga'").fetchone()[0])
t=Path('E:/backup_kenji/mov/amaraimusi_no_utabako/a030/a030text.txt').read_text(encoding='utf-8-sig').splitlines()
assert s['lyrics']=='\n'.join(t[2116:]).strip()
class P(HTMLParser):
 def __init__(self):super().__init__();self.files=[]
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if tag=='img': self.files.append(d['src'])
  if tag=='a' and d.get('href','').endswith('.html'):self.files.append(d['href'])
names=['index.html','songs.html','song-a030.html','character-a020-toga.html']+[f'character-a030-{c}.html' for c in ('ao','moku','neru','jin','sky-wings')]
for name in names:
 p=P();html=(root/name).read_text(encoding='utf-8');p.feed(html)
 for rel in p.files:
  path=root/rel
  assert path.is_file(),str(path)
  if path.suffix.lower() in ('.png','.jpg','.jpeg','.webp'):
   with Image.open(path) as img:img.verify()
 print('OK',name,len(p.files))
assert 'song-a030.html' in (root/'songs.html').read_text(encoding='utf-8')
assert 'song-a030.html' in (root/'character-a020-toga.html').read_text(encoding='utf-8')
print('thumbnail size',Image.open(root/'database'/s['thumbnail_path']).size)

