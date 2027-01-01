"""Original non-canonical reserved interior wave25; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04776'
SCENE='E04776'
ROW={'origin': 'E04776', 'entrance_id': '104776', 'model': 'Cite7', 'sx': '1.171666677', 'sy': '1.134122014', 'sz': '0.827586189', 'shell_width': '19.496533504', 'shell_depth': '8.474482578', 'ground_storey_height': '4.072632152', 'upper_storey_height': '3.527119464', 'storeys': '3', 'door_width': '2.647966690', 'door_height': '3.109762563', 'door_local_x': '0.000000000', 'threshold_x': '843.786953430', 'threshold_z': '2274.299726562', 'outward_x': '-0.269760225', 'outward_z': '-0.962927526'}
PROFILE=['Atelier des sachets de jardin', 'Atelier des sachets de jardin', 'occupants partagent herbier et textile', 'sachets_de_jardin', 'herbier', 'effets', 'textile', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:herbbox:sewingbox']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
