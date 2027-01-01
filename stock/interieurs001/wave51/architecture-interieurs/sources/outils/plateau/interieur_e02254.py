"""Original non-canonical reserved interior wave51; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02254'
SCENE='E02254'
ROW={'origin': 'E02254', 'entrance_id': '102254', 'model': 'Cite11', 'sx': '0.741111123', 'sy': '1.126537561', 'sz': '1.187068970', 'shell_width': '12.332089085', 'shell_depth': '12.155586255', 'ground_storey_height': '4.045396383', 'upper_storey_height': '3.503531816', 'storeys': '3', 'door_width': '1.674911138', 'door_height': '3.088965993', 'door_local_x': '0.000000000', 'threshold_x': '4407.657984772', 'threshold_z': '1808.185151367', 'outward_x': '-0.370557424', 'outward_z': '0.928809558'}
PROFILE=['Maison des porteurs de repas du soir', 'Maison des porteurs de repas du soir', 'occupants partagent formes et carte', 'maison_des_porteurs_de_repas_du_soir', 'formes', 'effets', 'carte', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:breadboard:bridge']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
