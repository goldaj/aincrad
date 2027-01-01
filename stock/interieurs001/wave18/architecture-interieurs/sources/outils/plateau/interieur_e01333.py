"""Original non-canonical reserved interior wave18; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v11 import construire as build,lancer
CLE='e01333'
SCENE='E01333'
ROW={'origin': 'E01333', 'entrance_id': '101333', 'model': 'Cite2', 'sx': '0.828888909', 'sy': '1.004620075', 'sz': '0.860344825', 'shell_width': '13.792711440', 'shell_depth': '8.809931008', 'ground_storey_height': '4.049623523', 'upper_storey_height': '3.124368434', 'storeys': '2', 'door_width': '1.873288934', 'door_height': '2.754668246', 'door_local_x': '0.000000000', 'threshold_x': '1638.955847626', 'threshold_z': '1619.436936035', 'outward_x': '0.444009742', 'outward_z': '0.896021958'}
PROFILE=['Maison des jeux tournants', 'Maison des jeux tournants', 'amis fabriquent toupies et pions de loisir', 'jeux_tournants', 'jetons', 'effets', 'pions', '594739', '9b826b', '8a815f', 'e8e0d2', '44372c', 'pairedplinth:top:beadtray']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
