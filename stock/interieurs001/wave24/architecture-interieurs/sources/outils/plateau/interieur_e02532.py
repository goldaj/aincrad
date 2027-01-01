"""Original non-canonical reserved interior wave24; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02532'
SCENE='E02532'
ROW={'origin': 'E02532', 'entrance_id': '102532', 'model': 'Cite1', 'sx': '1.352222236', 'sy': '1.011776090', 'sz': '0.864655173', 'shell_width': '22.500978011', 'shell_depth': '8.854068971', 'ground_storey_height': '3.781007247', 'upper_storey_height': '3.146623639', 'storeys': '3', 'door_width': '3.056022254', 'door_height': '2.774290038', 'door_local_x': '0.000000000', 'threshold_x': '3659.826814880', 'threshold_z': '1856.082775879', 'outward_x': '-0.454767851', 'outward_z': '0.890610017'}
PROFILE=['Atelier des correspondances en couleur', 'Atelier des correspondances en couleur', 'habitants décorent carnets et lettres', 'correspondances_couleur', 'lettres', 'effets', 'graphique', '735741', 'b18b5f', '6f728a', 'e5dcc9', '59422f', 'chestdesk:writingcase:tilemodel']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
