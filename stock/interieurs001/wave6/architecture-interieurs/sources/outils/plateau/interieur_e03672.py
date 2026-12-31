"""Original non-canonical interior, exact reserved inventory row wave6. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v6 import construire as build,lancer
CLE='e03672'
SCENE='E03672'
ROW={'origin': 'E03672', 'entrance_id': '103672', 'model': 'Cite4', 'sx': '1.267222227', 'sy': '1.047227383', 'sz': '1.123275835', 'shell_width': '21.086577861', 'shell_depth': '11.502344554', 'ground_storey_height': '4.009833648', 'upper_storey_height': '3.256877160', 'storeys': '2', 'door_width': '2.863922233', 'door_height': '2.871497483', 'door_local_x': '0.000000000', 'threshold_x': '1247.492772980', 'threshold_z': '2090.655013428', 'outward_x': '-0.382038352', 'outward_z': '0.924146470'}
PROFILE=['Foyer des lecteurs en petits groupes', 'Petits groupes de lecture', 'familles qui lisent autour de petites lampes', 'lecture_petits_groupes', 'manuscrit', 'assises', 'lampes', '5a4973', '9366b2', '6b5548', 'd0afde', '57756b', 'cabinet']
INDEX=20
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
