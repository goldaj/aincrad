"""Original non-canonical reserved interior wave73; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02450'
SCENE='E02450'
ROW={'origin': 'E02450', 'entrance_id': '102450', 'model': 'Cite3', 'sx': '0.759444446', 'sy': '1.093710423', 'sz': '1.061206872', 'shell_width': '12.637155578', 'shell_depth': '10.866758370', 'ground_storey_height': '3.927514127', 'upper_storey_height': '3.401439414', 'storeys': '3', 'door_width': '1.716344448', 'door_height': '2.998953979', 'door_local_x': '0.000000000', 'threshold_x': '2009.736770096', 'threshold_z': '1831.434387817', 'outward_x': '0.198170588', 'outward_z': '-0.980167546'}
PROFILE=['Salle des repas des maîtres de jardin', 'Salle des repas des maîtres de jardin', 'occupants partagent effets et herbier', 'salle_des_repas_des_maîtres_de_jardin', 'effets', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'steppedbench:breadboard:gardenlabel']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
