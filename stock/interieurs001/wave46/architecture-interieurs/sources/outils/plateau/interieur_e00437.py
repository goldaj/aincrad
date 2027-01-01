"""Original non-canonical reserved interior wave46; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00437'
SCENE='E00437'
ROW={'origin': 'E00437', 'entrance_id': '100437', 'model': 'Cite10', 'sx': '0.984999977', 'sy': '0.932957530', 'sz': '0.939655149', 'shell_width': '16.390399610', 'shell_depth': '9.622068726', 'ground_storey_height': '3.760751804', 'upper_storey_height': '2.901497918', 'storeys': '2', 'door_width': '2.226099947', 'door_height': '2.558169547', 'door_local_x': '0.000000000', 'threshold_x': '3258.739616394', 'threshold_z': '1369.630617371', 'outward_x': '0.359508268', 'outward_z': '-0.933141900'}
PROFILE=['Maison des peseurs et des scribes', 'Maison des peseurs et des scribes', 'occupants partagent formes et lettres', 'maison_des_peseurs_et_des_scribes', 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:scale:quillstand']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
