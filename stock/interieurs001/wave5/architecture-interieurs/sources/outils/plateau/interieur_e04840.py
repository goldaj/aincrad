"""Original non-canonical interior, exact reserved inventory row wave5. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v5 import construire as build,lancer
CLE='e04840'
SCENE='E04840'
ROW={'origin': 'E04840', 'entrance_id': '104840', 'model': 'Cite2', 'sx': '0.719444437', 'sy': '1.019252777', 'sz': '1.142241414', 'shell_width': '11.971555440', 'shell_depth': '11.696552081', 'ground_storey_height': '4.108607944', 'upper_storey_height': '3.169876137', 'storeys': '2', 'door_width': '1.625944429', 'door_height': '2.794791115', 'door_local_x': '0.000000000', 'threshold_x': '4265.748328094', 'threshold_z': '2284.452949829', 'outward_x': '0.336602260', 'outward_z': '-0.941646918'}
PROFILE=['Maison des familles de tisserands amateurs', 'Tisserands amateurs', 'familles qui fabriquent des échantillons de tissu', 'tissage_echantillons', 'textile', 'bancs', 'bobines', '6b5149', 'b59b79', '765d87', 'e6d9c6', '678277', 'cabinet']
INDEX=28
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
