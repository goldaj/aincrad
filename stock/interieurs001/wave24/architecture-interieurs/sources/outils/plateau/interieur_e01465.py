"""Original non-canonical reserved interior wave24; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01465'
SCENE='E01465'
ROW={'origin': 'E01465', 'entrance_id': '101465', 'model': 'Cite8', 'sx': '1.272777732', 'sy': '0.951463461', 'sz': '1.080172427', 'shell_width': '21.179021459', 'shell_depth': '11.060965657', 'ground_storey_height': '3.643153592', 'upper_storey_height': '2.959051363', 'storeys': '2', 'door_width': '2.876477674', 'door_height': '2.608912810', 'door_local_x': '0.000000000', 'threshold_x': '2280.047362518', 'threshold_z': '1640.951747437', 'outward_x': '-0.123428286', 'outward_z': '-0.992353495'}
PROFILE=['Cercle des reprises de tissus', 'Cercle des reprises de tissus', 'habitants étudient tissage et petits cadres', 'reprises_tissus', 'textile', 'effets', 'cordes', '63503c', 'a48764', '6c8390', 'e8e0d2', '504033', 'chestdesk:weavepanel:sewingbox']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
