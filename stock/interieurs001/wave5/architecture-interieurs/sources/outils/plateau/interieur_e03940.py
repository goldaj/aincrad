"""Original non-canonical interior, exact reserved inventory row wave5. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v5 import construire as build,lancer
CLE='e03940'
SCENE='E03940'
ROW={'origin': 'E03940', 'entrance_id': '103940', 'model': 'Cite11', 'sx': '0.765555563', 'sy': '0.999398410', 'sz': '0.983620702', 'shell_width': '12.738844565', 'shell_depth': '10.072275991', 'ground_storey_height': '3.588839691', 'upper_storey_height': '3.108129056', 'storeys': '3', 'door_width': '1.730155572', 'door_height': '2.740350441', 'door_local_x': '0.000000000', 'threshold_x': '1866.957251434', 'threshold_z': '2135.316538696', 'outward_x': '-0.300372877', 'outward_z': '-0.953821857'}
PROFILE=['Maison des ateliers de petits jouets', 'Petits jouets', 'familles qui exposent jeux et figurines', 'jouets_balanciers', 'pions', 'bancs', 'maquettes', '735741', 'c0a376', '986a72', 'e8d9bc', '667a62', 'atelier']
INDEX=22
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
