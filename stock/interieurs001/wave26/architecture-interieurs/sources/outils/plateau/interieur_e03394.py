"""Original non-canonical reserved interior wave26; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03394'
SCENE='E03394'
ROW={'origin': 'E03394', 'entrance_id': '103394', 'model': 'Cite8', 'sx': '0.852222255', 'sy': '1.065785527', 'sz': '1.018103432', 'shell_width': '14.180978321', 'shell_depth': '10.425379144', 'ground_storey_height': '4.080892784', 'upper_storey_height': '3.314592990', 'storeys': '2', 'door_width': '1.926022296', 'door_height': '2.922383916', 'door_local_x': '0.000000000', 'threshold_x': '2493.392060852', 'threshold_z': '2015.703063354', 'outward_x': '-0.590464827', 'outward_z': '-0.807063373'}
PROFILE=['Maison des tissus teints et échantillons', 'Maison des tissus teints et échantillons', 'occupants partagent textile et graphique', 'tissus_teints_et_échantillons', 'textile', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:weavepanel:pigmenttray']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
