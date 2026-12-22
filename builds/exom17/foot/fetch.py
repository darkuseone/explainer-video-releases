import requests,json,time,os
S=requests.Session();S.headers['User-Agent']='MarkusBrownExplainerBot/1.0 (darkuseone@github; educational video)'
F={'orion_dust':"File:Dust and Drama in the Orion Nebula from NASA and ESA Images (JPL-20221122-SOLSYSf-0001-Orion Dust and Death).webm",
'orion_3d':"File:Orion Nebula 3D Fly-Through - HST.ogv",
'orion_hubble':"File:Flight through Orion Nebula in visible light (Hubblecast 106b excerpt).webm",
'webb_orbit':"File:Animation Of Webb's Orbit.webm",
'webb_l2':"File:Webb at L2 (SVS20350 - WEBB L2 4k 30fps proRes).webm",
'webb_deploy':"File:James-Webb-Space-Telescope-Deployment-Sequence- Nominal.webm",
'jup_orbits':"File:Jupiter Moon Orbits.ogv",
'zoom_moon_jup':"File:Zooming in on the Moon and Jupiter.webm",
'juno_io':"File:Video - Jupiter and Io - NASA Juno's Full Polar orbit n 46 (52490615600).webm",
'moon_lro':"File:LROC wac 643nm Moon rotation1080px.ogv",
'transit4k':"File:Transit method variable-size planet 4K.webm",
'hotplanet':"File:Weather on Exoplanet WASP-121b (Tylos) (SVS31272 - PBXGBHVGFRHCFNG1B21DA 1080).webm",
'moonset':"File:2011-09-02 21-39-53-timelapse-moonset-salbert-47.659722-6.812677.ogv",
'moonrise':"File:Moon rising over Joshua Trees (29952161293).webm",
'orion_lw':"File:Long-wavelength NIRCam Orion mosaic in ESASky (ann2301b).jpg",
'orion_sw':"File:Short-wavelength NIRCam Orion mosaic in ESASky (ann2301a).jpg"}
meta={}
for k,t in F.items():
    for a in range(5):
        try:
            r=S.get('https://commons.wikimedia.org/w/api.php',params={'action':'query','titles':t,'prop':'imageinfo','iiprop':'url|size|extmetadata','format':'json'},timeout=60)
            p=list(r.json()['query']['pages'].values())[0];break
        except Exception as e: time.sleep(5*(a+1))
    ii=p['imageinfo'][0];em=ii['extmetadata']
    import re
    art=re.sub('<[^>]+>','',em.get('Artist',{}).get('value',''))
    meta[k]=dict(title=t,url=ii['url'],page=ii.get('descriptionurl'),w=ii['width'],h=ii['height'],license=em.get('LicenseShortName',{}).get('value'),artist=art.strip()[:200],credit=re.sub('<[^>]+>','',em.get('Credit',{}).get('value',''))[:200])
    ext=os.path.splitext(ii['url'].split('?')[0])[1]
    fn=k+ext
    import glob
    if glob.glob(k+'.*'): fn=glob.glob(k+'.*')[0]
    if not os.path.exists(fn):
        for a in range(8):
            rr=S.get(ii['url'],timeout=600)
            if rr.status_code==200: open(fn,'wb').write(rr.content);break
            print('retry',k,rr.status_code);time.sleep(30*(a+1))
    meta[k]['file']=fn;print(k,fn,meta[k]['license'],meta[k]['artist'][:60],flush=True)
    time.sleep(4)
json.dump(meta,open('meta.json','w'),indent=1,ensure_ascii=False)
