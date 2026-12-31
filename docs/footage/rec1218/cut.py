# Re-cuts the clip bank from the original iPhone recording (ScreenRecording 18.12.2026, not in the repo).
# usage: SRC=rec.mp4 python3 cut.py [name ...]     Clips: 2000x920, 25 fps, no audio.
import os,sys,subprocess
B=os.path.dirname(os.path.abspath(__file__))+'/'
CUTS={ # name: (start s, duration s, what)
'field_fight':(0,33,'луг, бой с монстрами, левелап'),
'load_xmas':(35,3,'загрузочный экран с ёлкой'),
'dark_village':(39,11,'прибытие в деревню тёмных эльфов'),
'map_village':(62,5,'карта деревни'),
'merchants':(92,16,'площадь с торговцами'),
'weapon_shop':(220,22,'лавка оружия, список покупки'),
'try_weapon':(270,5,'примерка оружия'),
'buy_pants':(311,14,'лавка брони: штаны, рубахи'),
'buy_confirm':(362,14,'выбор штанов и «Купить»'),
'inventory':(391,20,'инвентарь, надевает вещи на персонажа'),
'menu':(446,6,'главное меню'),
'target':(480,22,'окно «Выбор цели»'),
'community':(540,14,'Community Board и прогресс'),
'autoloot':(590,18,'настройки автолута'),
'teleport':(670,28,'телепорт: список зон и мета-боссов'),
'fly_load':(697,6,'перелёт, загрузка'),
'hills':(720,22,'рыжие холмы и снег'),
'shop_tryon':(759,34,'магазин и примерка брони/оружия на персонаже'),
'shield_tryon':(826,9,'примерка щита'),
'elf_village':(983,24,'эльфийская деревня днём'),
'world_map':(1008,32,'карта мира, рейды и монстры'),
}
src=os.environ['SRC']
for n,(t,d,_) in CUTS.items():
    if len(sys.argv)>1 and n not in sys.argv[1:]: continue
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',src,'-t',str(d),'-an','-vf','fps=25,scale=2000:920:flags=lanczos','-c:v','libx264','-preset','medium','-crf','24','-pix_fmt','yuv420p','-movflags','+faststart',B+n+'.mp4'],check=True,stdin=subprocess.DEVNULL)
    print(n,round(os.path.getsize(B+n+'.mp4')/1e6,1),'MB',flush=True)
