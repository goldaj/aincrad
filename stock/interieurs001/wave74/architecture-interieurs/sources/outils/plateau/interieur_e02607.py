"""Original non-canonical reserved interior wave74; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02607'
SCENE='E02607'
ROW={'origin': 'E02607', 'entrance_id': '102607', 'model': 'Cite7', 'sx': '1.093888847', 'sy': '0.946715057', 'sz': '1.014655153', 'shell_width': '18.202310407', 'shell_depth': '10.390068763', 'ground_storey_height': '3.399653769', 'upper_storey_height': '2.944283827', 'storeys': '3', 'door_width': '2.472188793', 'door_height': '2.595892686', 'door_local_x': '0.000000000', 'threshold_x': '4341.936191101', 'threshold_z': '1871.571687012', 'outward_x': '-0.347263040', 'outward_z': '0.937767765'}
PROFILE=['Cabinet des flacons de reliefs en bois', 'Cabinet des flacons de reliefs en bois', 'occupants partagent formes et graphique', 'cabinet_des_flacons_de_reliefs_en_bois', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:bottle:moulding']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
