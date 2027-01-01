"""Original non-canonical reserved interior wave50; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00666'
SCENE='E00666'
ROW={'origin': 'E00666', 'entrance_id': '100666', 'model': 'Cite5', 'sx': '0.808333318', 'sy': '1.035974026', 'sz': '0.820689679', 'shell_width': '13.450666419', 'shell_depth': '8.403862315', 'ground_storey_height': '3.871434934', 'upper_storey_height': '3.221879220', 'storeys': '3', 'door_width': '1.826833300', 'door_height': '2.840640779', 'door_local_x': '0.000000000', 'threshold_x': '2271.265283661', 'threshold_z': '1447.476826477', 'outward_x': '-0.558034831', 'outward_z': '0.829817527'}
PROFILE=['Atelier des modèles de cheminées', 'Atelier des modèles de cheminées', 'occupants partagent formes et graphique', 'atelier_des_modèles_de_cheminées', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:modelarch:candlestand']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
