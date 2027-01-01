"""Original non-canonical reserved interior wave44; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01779'
SCENE='E01779'
ROW={'origin': 'E01779', 'entrance_id': '101779', 'model': 'Cite7', 'sx': '0.884444443', 'sy': '1.075549364', 'sz': '0.923275846', 'shell_width': '14.717155529', 'shell_depth': '9.454344663', 'ground_storey_height': '3.862297766', 'upper_storey_height': '3.344958522', 'storeys': '3', 'door_width': '1.998844441', 'door_height': '2.949156356', 'door_local_x': '0.000000000', 'threshold_x': '3748.247110138', 'threshold_z': '1702.231570129', 'outward_x': '0.416122086', 'outward_z': '-0.909308754'}
PROFILE=['Salle des lanternes de réunion', 'Salle des lanternes de réunion', 'occupants partagent formes et lettres', 'salle_des_lanternes_de_réunion', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:candlestand:ledgeropen']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
