"""Original non-canonical reserved interior wave53; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03779'
SCENE='E03779'
ROW={'origin': 'E03779', 'entrance_id': '103779', 'model': 'Cite5', 'sx': '1.404999954', 'sy': '1.031357169', 'sz': '0.866379290', 'shell_width': '23.379199237', 'shell_depth': '8.871723931', 'ground_storey_height': '3.854181741', 'upper_storey_height': '3.207520796', 'storeys': '3', 'door_width': '3.175299896', 'door_height': '2.827981358', 'door_local_x': '0.000000000', 'threshold_x': '740.708136292', 'threshold_z': '2103.409983215', 'outward_x': '-0.270936485', 'outward_z': '-0.962597227'}
PROFILE=['Salle des dessins de carreaux bleus', 'Salle des dessins de carreaux bleus', 'occupants partagent graphique et formes', 'salle_des_dessins_de_carreaux_bleus', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:slate:measure']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
