# usage: hz_music.py <workdir> <in.mp4> <starts.txt> <music.wav> <music_in_s> <out.mp4>
# Music bed from the transition (st['X']) to the end: music_in_s is the track position played at st['X'].
# Loudness-matched (-14 LUFS) then -11 dB, ducked by the programme audio (sidechain), faded at both ends.
import sys,os,ast,subprocess,json
os.chdir(sys.argv[1]); inp,stf,mus,mi,out=sys.argv[2],sys.argv[3],sys.argv[4],float(sys.argv[5]),sys.argv[6]
st=ast.literal_eval(open(stf).read())
T=float(json.loads(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','json',inp],capture_output=True,text=True).stdout)['format']['duration'])
t0=st['X']; L=T-t0; ms=int(t0*1000)
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import variants
S=variants.S['A']; nxt={S[i][0]:(st[S[i+1][0]] if i+1<len(S) else T) for i in range(len(S))}
REAL=[(st[sid],nxt[sid]) for sid,kind,*_ in S if kind=='talk']
fc=(f"[1:a]atrim={mi}:{mi+L+0.5},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-14:TP=-2,volume=-11dB,"
    f"afade=t=in:d=0.15,afade=t=out:st={L-1.0:.2f}:d=1.0,atrim=0:{L:.3f},adelay={ms}|{ms},apad,"
    # his real (outdoor, windy) lines need more room than the narration: a further -8 dB under each, 0.2 s ramps
    +''.join(f"volume=eval=frame:volume='1-0.6*clip((t-{ra-0.2:.2f})/0.2,0,1)*clip(({rb+0.2:.2f}-t)/0.2,0,1)'," for ra,rb in REAL)
    +"anull[m];"
    f"[0:a]asplit=2[a][sc];[m][sc]sidechaincompress=threshold=0.03:ratio=4:attack=15:release=350[md];"
    f"[a][md]amix=inputs=2:normalize=0:duration=first,aresample=192000,alimiter=limit=0.79:level=false,aresample=48000[o]")
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',inp,'-i',mus,'-filter_complex',fc,'-map','0:v','-map','[o]','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',out],check=True)
print('music ok',round(t0,2),'->',round(T,2))
