from pathlib import Path
import json
p=Path('C:/Users/user/git/note_prg/character_database/database/work/a030.json')
d=json.loads(p.read_text(encoding='utf8'))
d['song']['worldview']='山の中に転がる大きな石の下には、虫たちが暮らす小さな町が広がっている。湿った土の道、入り組んだ木の根、苔に覆われた石垣、朝露の水路、落ち葉や小枝で造られた家々がある。石の下高校の軽音楽部では、種族も性格も異なる5人が古びた部室でロックを演奏する。暗く狭く湿った石の下は彼らにとって大切な故郷であり、自分自身と向き合い青春を過ごす場所。石の隙間から差す光は外の世界への憧れを象徴する。地上で活躍する人気バンドSKY WINGSはポスターや会話で紹介される。'
for i,colors in [(0,'灰色、黒、濃紺'),(2,'茶色、灰褐色、ベージュ、カーキ'),(3,'黒、褐色'),(4,'黒、濃い赤褐色')]:
 d['characters'][i]['colors']=colors
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')

