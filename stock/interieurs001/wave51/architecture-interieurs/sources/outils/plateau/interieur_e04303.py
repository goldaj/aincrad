"""Original non-canonical reserved interior wave51; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04303'
SCENE='E04303'
ROW={'origin': 'E04303', 'entrance_id': '104303', 'model': 'Cite4', 'sx': '0.860000020', 'sy': '0.953928709', 'sz': '0.950862046', 'shell_width': '14.310400338', 'shell_depth': '9.736827354', 'ground_storey_height': '3.652593027', 'upper_storey_height': '2.966718285', 'storeys': '2', 'door_width': '1.943600046', 'door_height': '2.615672520', 'door_local_x': '0.000000000', 'threshold_x': '1205.933528290', 'threshold_z': '2197.739389038', 'outward_x': '0.432085738', 'outward_z': '-0.901832532'}
PROFILE=['Maison des lentilles de veille', 'Maison des lentilles de veille', 'occupants partagent formes et lettres', 'maison_des_lentilles_de_veille', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:candlestand:writingcase']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
