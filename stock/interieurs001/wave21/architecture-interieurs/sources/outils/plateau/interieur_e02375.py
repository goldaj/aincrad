"""Original non-canonical reserved interior wave21; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02375'
SCENE='E02375'
ROW={'origin': 'E02375', 'entrance_id': '102375', 'model': 'Cite1', 'sx': '1.326111104', 'sy': '0.960929751', 'sz': '0.868103424', 'shell_width': '22.066488765', 'shell_depth': '8.889379066', 'ground_storey_height': '3.590994481', 'upper_storey_height': '2.988491527', 'storeys': '3', 'door_width': '2.997011094', 'door_height': '2.634869378', 'door_local_x': '0.000000000', 'threshold_x': '4230.648048401', 'threshold_z': '1828.582965698', 'outward_x': '-0.405460696', 'outward_z': '0.914112479'}
PROFILE=['Cercle des petites plantes séchées', 'Cercle des petites plantes séchées', 'amateurs classent herbiers et étiquettes', 'plantes_sechees', 'herbier', 'effets', 'pots', '63503c', 'a48764', '65766c', 'e5dcc9', '504033', 'pairedplinth:herbariumopen:gardenlabel']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
