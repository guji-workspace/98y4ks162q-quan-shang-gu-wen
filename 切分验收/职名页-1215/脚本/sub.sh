V=$1; ARM=$2; EM=$3
python3 - <<P > /home/user/work/p_${V}_$ARM.json
import json
d=json.load(open('/home/user/work/vols.json'))['$V']
rs={"mem_gb":4,"frame_edge_near":0.35,"snap_cut":0.45,"body_slots_tol":-100,"slots_frame_period":True,"head_frag_fold":0.3,"roster_cols":{int(k):v for k,v in d['roster_cols'].items()}}
if '$EM'!='0': rs["roster_em"]=float('$EM')
print(json.dumps({"row_segment":rs}))
P
PAGES=$(python3 -c "import json;print(json.load(open('/home/user/work/vols.json'))['$V']['pages'])")
/opt/guji-venv/bin/guji job submit --kind rerun --book $V --book-id 98y4ks162q --cv bf290786bf104f1118f79a70b4b2c00d1d36cdda --pipeline keben_body_v2 --fresh --pages "$PAGES" --params "$(cat /home/user/work/p_${V}_$ARM.json)" --override '{"glyph_pin":13}' --change roster-$ARM --note "职名列走 roster_cols（SGW 职名页按职名切 12-14）" --why "试 roster_cols 切题署/职名列 arm $ARM" 2>&1 | tail -3
