# 把 src/en 的英文統一成美式拼法與標點（主耀 2026-12-22 決定）。可以重複執行；新譯的時代譯完也跑一次。
import re, glob, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = {'centre': 'center', 'centres': 'centers', 'centred': 'centered', 'favour': 'favor', 'favours': 'favors', 'favoured': 'favored', 'favourite': 'favorite',
     'colour': 'color', 'colours': 'colors', 'coloured': 'colored', 'honour': 'honor', 'honours': 'honors', 'honoured': 'honored', 'dishonour': 'dishonor',
     'labour': 'labor', 'labours': 'labors', 'laboured': 'labored', 'labourer': 'laborer', 'labourers': 'laborers',
     'neighbour': 'neighbor', 'neighbours': 'neighbors', 'neighbouring': 'neighboring', 'harbour': 'harbor', 'valour': 'valor', 'splendour': 'splendor',
     'rumour': 'rumor', 'rumours': 'rumors', 'saviour': 'savior', 'behaviour': 'behavior', 'humour': 'humor', 'armour': 'armor', 'vigour': 'vigor', 'odour': 'odor', 'endeavour': 'endeavor',
     'sceptre': 'scepter', 'metre': 'meter', 'metres': 'meters', 'kilometre': 'kilometer', 'kilometres': 'kilometers', 'centimetre': 'centimeter', 'centimetres': 'centimeters',
     'theatre': 'theater', 'sombre': 'somber', 'fibre': 'fiber', 'litre': 'liter', 'litres': 'liters', 'spectre': 'specter',
     'tonne': 'ton', 'tonnes': 'tons', 'storey': 'story', 'storeys': 'stories', 'defence': 'defense', 'offence': 'offense', 'offences': 'offenses', 'pretence': 'pretense', 'licence': 'license',
     'practise': 'practice', 'practised': 'practiced', 'practising': 'practicing', 'fulfil': 'fulfill', 'fulfils': 'fulfills', 'fulfilment': 'fulfillment', 'fulfilments': 'fulfillments',
     'travelled': 'traveled', 'travelling': 'traveling', 'traveller': 'traveler', 'travellers': 'travelers', 'quarrelling': 'quarreling', 'quarrelled': 'quarreled',
     'labelled': 'labeled', 'modelled': 'modeled', 'cancelled': 'canceled', 'counsellor': 'counselor', 'counsellors': 'counselors', 'marvellous': 'marvelous', 'jewellery': 'jewelry',
     'levelled': 'leveled', 'signalled': 'signaled', 'channelled': 'channeled', 'channelling': 'channeling', 'chiselled': 'chiseled', 'shovelled': 'shoveled', 'marshalled': 'marshaled',
     'skilful': 'skillful', 'wilful': 'willful', 'enrol': 'enroll', 'instalment': 'installment', 'woollen': 'woolen',
     'grey': 'gray', 'plough': 'plow', 'ploughed': 'plowed', 'ploughboy': 'plowboy', 'ploughing': 'plowing', 'mould': 'mold', 'moulded': 'molded',
     'towards': 'toward', 'afterwards': 'afterward', 'backwards': 'backward', 'forwards': 'forward', 'whilst': 'while', 'amongst': 'among',
     'learnt': 'learned', 'dreamt': 'dreamed', 'spelt': 'spelled', 'leant': 'leaned', 'ageing': 'aging', 'catalogue': 'catalog', 'programme': 'program', 'cheque': 'check',
     'recognise': 'recognize', 'recognised': 'recognized', 'realise': 'realize', 'realised': 'realized', 'organise': 'organize', 'organised': 'organized', 'organisation': 'organization',
     'baptise': 'baptize', 'baptised': 'baptized', 'civilisation': 'civilization', 'civilisations': 'civilizations', 'criticise': 'criticize', 'emphasise': 'emphasize', 'apologise': 'apologize',
     'symbolise': 'symbolize', 'analyse': 'analyze', 'paralysed': 'paralyzed', 'mummy': 'mommy', 'manoeuvre': 'maneuver', 'mediaeval': 'medieval', 'judgement': 'judgment', 'sceptical': 'skeptical',
     'draught': 'draft', 'kerb': 'curb', 'tyre': 'tire', 'pyjamas': 'pajamas', 'aluminium': 'aluminum', 'cosy': 'cozy', 'moustache': 'mustache', 'sulphur': 'sulfur', 'axe': 'ax', 'storeyed': 'storied'}
PHR = [('about a football pitch and a half', 'about a football field and a half'), ('three-storey', 'three-story'), ('Dr James', 'Dr. James'), ('St Bartholomew', 'St. Bartholomew'), ('St Martin', 'St. Martin')]
MON = 'January|February|March|April|May|June|July|August|September|October|November|December'
def conv(s):
    def w(m):
        x = m.group(0); k = x.lower()
        if k not in W: return x
        y = W[k]
        return y.capitalize() if x[0].isupper() else y
    s = re.sub(r"[A-Za-z]+", w, s)
    for a, b in PHR: s = s.replace(a, b)
    s = re.sub(r'\b(\d{1,2}) (%s)\b' % MON, r'\2 \1', s)          # 31 October → October 31
    s = s.replace('”.', '.”').replace('”,', ',”')                  # 美式：句號、逗號放在引號裡
    s = s.replace('’.”', '.’”').replace('’,”', ',’”')
    for q in '?!': s = s.replace(q + ',”', q + '”').replace(q + '.”', q + '”').replace(q + ',’', q + '’').replace(q + '.’', q + '’')
    s = s.replace('…,”', '…”')
    return s
if __name__ == '__main__':
    fs = sorted(glob.glob(ROOT + '/src/en/*.en') + glob.glob(ROOT + '/src/en/u*.txt')) + [ROOT + '/src/en/ui.tsv']
    n = 0
    for f in fs:
        s = open(f, encoding='utf-8').read()
        if f.endswith('ui.tsv'):
            t = '\n'.join((l.split('\t')[0] + '\t' + conv(l.split('\t', 1)[1])) if '\t' in l else l for l in s.split('\n'))
        else: t = conv(s)
        if t != s: n += 1; open(f, 'w', encoding='utf-8').write(t)
    print('美式化：改了', n, '個檔')
