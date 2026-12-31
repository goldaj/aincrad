"""Original non-canonical interior, generated from exact reserved inventory row. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch import construire as build,lancer
CLE='e04399'
SCENE='E04399'
ROW={'origin': 'E04399', 'entrance_id': '104399', 'model': 'Rue5', 'sx': '1.107777741', 'sy': '1.112511039', 'sz': '1.188793096', 'shell_width': '18.433421617', 'shell_depth': '12.173241299', 'ground_storey_height': '4.384406004', 'upper_storey_height': '3.459909331', 'storeys': '2', 'door_width': '2.058251044', 'door_height': '2.969291963', 'door_local_x': '0.000000000', 'threshold_x': '2355.350418396', 'threshold_z': '2223.441695557', 'outward_x': '-0.639036346', 'outward_z': '0.769176539'}
PROFILE=['Le fruitier des marcheurs', 'Fruitier des marcheurs', 'fruitier et lieu de repos des voyageurs', 'bancs', 'fruits', 'lits', 'thermos', '645044', 'b99d66', '6e795b', 'e7d2ab', '55566f', 'salon']
INDEX=13
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
