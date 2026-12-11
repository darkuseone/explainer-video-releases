from ruaccent import RUAccent
acc=RUAccent(); acc.load(omograph_model_size='turbo3.1', use_dictionary=True, tiny_mode=False)
L=open('/workspace/scipop/exomoons-storm58/script.txt').read().strip().split('\n')
out=[]
for l in L:
    s=acc.process_all(l)
    # convert +vowel to vowel+U+0301
    import re
    s=re.sub(r'\+([аеёиоуыэюяАЕЁИОУЫЭЮЯ])', lambda m: m.group(1)+'\u0301', s)
    out.append(s); print(s)
open('/workspace/scipop/exomoons-storm58/prod/vo/accented_raw.txt','w').write('\n'.join(out)+'\n')
