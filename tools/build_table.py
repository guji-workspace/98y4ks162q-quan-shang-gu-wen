import json,os,glob
from PIL import Image,ImageDraw
import hashlib
T={481:[6,9,14,19],493:[4,5,9,10,12,14,15,17,55,57,62,63,65,121,122,126,129,143,145,147,148,150,151,153,154,155,159,160,161],495:[17],498:[9,61,93]}
VOL={481:('011','CADAL08000481','全漢文',['SSID-12341208','漢文 卷56-63']),493:('023','CADAL08000493','全後漢文',['SSID-12341220','後漢 卷90-98']),495:('025','CADAL08000495','全三國文',['SSID-12341222','全三國 卷1-7']),498:('028','CADAL08000498','全三國文',['SSID-12341225','全三國 卷23-29'])}
RANGES={481:{56:(2,23),57:(24,51),58:(52,69),59:(70,91),60:(92,113),61:(114,131),62:(132,147),63:(148,161)},
 493:{90:(2,21),91:(22,35),92:(36,59),93:(60,83),94:(84,105),95:(106,113),96:(114,135),97:(136,157),98:(158,179)},
 495:{1:(16,37)},498:{23:(2,25),24:(26,47),25:(48,73),26:(74,97),27:(98,119),28:(120,143),29:(144,161)}}
NUM='零一二三四五六七八九十'
def cn(n):
    if n<=10: return NUM[n]
    if n<20: return '十'+NUM[n-10]
    if n<100: return NUM[n//10]+'十'+(NUM[n%10] if n%10 else '')
    return str(n)
# 页表 sha
import sys
rep=json.load(open('patch_report.json'))
rows=[]
for n,ps in T.items():
    vol,cid,zhong,(sid,sname)=VOL[n]
    reasons=json.load(open(f'regs/reasons{n}.json'))
    for p in ps:
        j=[k for k,(a,b) in RANGES[n].items() if a<=p<=b][0]
        a=RANGES[n][j][0]; off=p-a
        leaf=off//2+1; side='a' if off%2==0 else 'b'
        r=rep[str(n)][str(p)]
        sha=hashlib.sha256(open(r['file'],'rb').read()).hexdigest()[:12]
        rows.append(dict(vol=vol,cadal=cid,page=p,zhong=zhong,juan=j,juan_title=f'{zhong}卷{cn(j)}',leaf=leaf,side=side,
            reason=reasons[str(p)],src_set='SSID',src_file=f'{sid} 全上古三代秦漢三國六朝文 {sname}.pdf',src_page=p,
            patch_png=f'补页图/{vol}/{p:04d}.png',frame_scale=r['scale'],frame_offset=r['offset'],canvas=r['size']))
json.dump(rows,open('补页对照表.json','w'),ensure_ascii=False,indent=1)
print(len(rows))
