"""Original non-canonical reserved interior wave65; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02740'
SCENE='E02740'
ROW={'origin': 'E02740', 'entrance_id': '102740', 'model': 'Cite7', 'sx': '1.086111104', 'sy': '1.036372900', 'sz': '0.956896528', 'shell_width': '18.072888763', 'shell_depth': '9.798620444', 'ground_storey_height': '3.721615084', 'upper_storey_height': '3.223119719', 'storeys': '3', 'door_width': '2.454611094', 'door_height': '2.841734492', 'door_local_x': '0.000000000', 'threshold_x': '1059.377244873', 'threshold_z': '1895.491632385', 'outward_x': '0.534204831', 'outward_z': '0.845355073'}
PROFILE=['Atelier des navettes à motif de fleurs nocturnes', 'Atelier des navettes à motif de fleurs nocturnes', 'occupants partagent formes et herbier', 'atelier_des_navettes_à_motif_de_fleurs_nocturnes', 'formes', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'bench:shuttle:herbariumopen']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
