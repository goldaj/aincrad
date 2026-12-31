"""Original non-canonical reserved interior wave10; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v4 import construire as build,lancer
CLE='l0362'
SCENE='L0362'
ROW={'origin': 'L0362', 'entrance_id': '300362', 'model': 'Logette5', 'sx': '1.278647625', 'sy': '0.952199996', 'sz': '1.234662906', 'shell_width': '11.927225050', 'shell_depth': '7.783314958', 'ground_storey_height': '3.855457782', 'upper_storey_height': '3.152734185', 'storeys': '2', 'door_width': '2.360383517', 'door_height': '2.739479387', 'door_local_x': '3.844893410', 'threshold_x': '3315.327106093', 'threshold_z': '4572.300896394', 'outward_x': '0.172616379', 'outward_z': '0.984989130'}
PROFILE=['Logette des goûters de quartier', 'Goûters quartier', 'petit salon où des proches se retrouvent', 'teanook', 'tasses', 'vaisselle', 'pain', '605243', 'a69267', '54697a', 'e3d8b6', '685475', 'vie']
INDEX=25
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
