"""Original non-canonical reserved interior wave23; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02007'
SCENE='E02007'
ROW={'origin': 'E02007', 'entrance_id': '102007', 'model': 'Cite2', 'sx': '1.314444429', 'sy': '1.023135066', 'sz': '1.118103461', 'shell_width': '21.872355299', 'shell_depth': '11.449379445', 'ground_storey_height': '4.124257451', 'upper_storey_height': '3.181950055', 'storeys': '2', 'door_width': '2.970644410', 'door_height': '2.805436351', 'door_local_x': '0.000000000', 'threshold_x': '1131.430302124', 'threshold_z': '1750.803034973', 'outward_x': '-0.548439197', 'outward_z': '-0.836190437'}
PROFILE=['Atelier des cartes de voisinage', 'Atelier des cartes de voisinage', 'habitants imaginent des chemins de cité non canoniques', 'cartes_voisinage', 'carte', 'effets', 'lettres', '735741', 'b18b5f', '9a7567', 'e9dfcf', '59422f', 'steppedbench:routeboard:writingcase']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
