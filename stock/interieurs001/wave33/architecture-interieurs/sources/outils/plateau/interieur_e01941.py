"""Original non-canonical reserved interior wave33; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01941'
SCENE='E01941'
ROW={'origin': 'E01941', 'entrance_id': '101941', 'model': 'Cite7', 'sx': '1.278888882', 'sy': '1.139923930', 'sz': '1.136206910', 'shell_width': '21.280711000', 'shell_depth': '11.634758756', 'ground_storey_height': '4.093466833', 'upper_storey_height': '3.545163423', 'storeys': '3', 'door_width': '2.890288874', 'door_height': '3.125671417', 'door_local_x': '0.000000000', 'threshold_x': '1153.918287659', 'threshold_z': '1738.087349548', 'outward_x': '-0.524580383', 'outward_z': '-0.851360923'}
PROFILE=['Atelier des petites maquettes de portes', 'Atelier des petites maquettes de portes', 'occupants partagent maquette et plans', 'atelier_des_petites_maquettes_de_portes', 'maquette', 'effets', 'plans', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:modelarch:moulding']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
