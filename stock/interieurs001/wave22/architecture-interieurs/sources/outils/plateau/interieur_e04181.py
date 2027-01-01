"""Original non-canonical reserved interior wave22; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v17 import construire as build,lancer
CLE='e04181'
SCENE='E04181'
ROW={'origin': 'E04181', 'entrance_id': '104181', 'model': 'Cite6', 'sx': '1.381666684', 'sy': '0.951969385', 'sz': '0.916379302', 'shell_width': '22.990933622', 'shell_depth': '9.383724048', 'ground_storey_height': '3.837388592', 'upper_storey_height': '2.960624788', 'storeys': '2', 'door_width': '3.122566706', 'door_height': '2.610300054', 'door_local_x': '0.000000000', 'threshold_x': '1509.905337524', 'threshold_z': '2176.843616638', 'outward_x': '0.354943800', 'outward_z': '-0.934887640'}
PROFILE=['Salle des souvenirs de jardins', 'Salle des souvenirs de jardins', 'habitants conservent herbiers et petits plans', 'souvenirs_jardins', 'herbier', 'effets', 'souvenirs', '735741', 'b18b5f', '9a7567', 'ded9ca', '59422f', 'pairedplinth:herbariumopen:routeboard']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
