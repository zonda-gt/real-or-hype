# Publish one file as a TRIAL reel (graduation MANUAL) and as a NORMAL reel on the account in INSTAGRAM_USER_ID,
# with a direct (resumable) upload via the Facebook/Unified Login token. One log per mode: never posts twice.
import os,sys,json,time,requests
vid,capf,logdir=sys.argv[1],sys.argv[2],sys.argv[3]; caption=open(capf,encoding='utf-8').read().strip()
tok=os.environ['INSTAGRAM_FB_TOKEN']; uid=os.environ['INSTAGRAM_USER_ID']; B='https://graph.facebook.com/v24.0'
def clean(x): return json.dumps(x).replace(tok,'***')[:500]
os.makedirs(logdir,exist_ok=True); out={}
for mode in ('trial','normal'):
    lg=f'{logdir}/{os.path.basename(vid)}.{mode}.ig.json'; st=json.load(open(lg)) if os.path.exists(lg) else {}
    save=lambda: json.dump(st,open(lg,'w'),indent=1)
    if st.get('media_id'): print(mode,'already published',st.get('permalink')); out[mode]=st.get('permalink'); continue
    if not st.get('container'):
        data={'media_type':'REELS','upload_type':'resumable','caption':caption,'access_token':tok}
        if mode=='trial': data['trial_params']=json.dumps({'graduation_strategy':'MANUAL'})
        r=requests.post(f'{B}/{uid}/media',data=data,timeout=120); d=r.json()
        if 'id' not in d: print(mode,'create failed',r.status_code,clean(d)); continue
        st.update(container=d['id'],uri=d.get('uri')); save()
        uri=d.get('uri') or f"https://rupload.facebook.com/ig-api-upload/v24.0/{d['id']}"
        with open(vid,'rb') as fh:
            u=requests.post(uri,headers={'Authorization':f'OAuth {tok}','offset':'0','file_size':str(os.path.getsize(vid))},data=fh,timeout=900)
        if u.status_code!=200: print(mode,'upload failed',u.status_code,clean(u.text)); continue
        st['uploaded']=True; save(); print(mode,'uploaded')
    for _ in range(90):
        d=requests.get(f"{B}/{st['container']}",params={'fields':'status_code,status','access_token':tok},timeout=60).json()
        if d.get('status_code') in ('FINISHED','ERROR','EXPIRED'): break
        time.sleep(10)
    if d.get('status_code')!='FINISHED':
        print(mode,'processing:',clean(d))
        if d.get('status_code') in ('ERROR','EXPIRED'): st.pop('container',None); save()
        continue
    p=requests.post(f'{B}/{uid}/media_publish',data={'creation_id':st['container'],'access_token':tok},timeout=120).json()
    if 'id' not in p: print(mode,'publish failed',clean(p)); continue
    st['media_id']=p['id']; save()
    i=requests.get(f"{B}/{p['id']}",params={'fields':'permalink,media_product_type,is_shared_to_feed','access_token':tok},timeout=60).json()
    st.update(permalink=i.get('permalink'),posted=time.strftime('%Y-%m-%dT%H:%M:%S')); save()
    print(mode,'PUBLISHED',i); out[mode]=i.get('permalink')
print('RESULT',out)
