"""Original non-canonical reserved interior wave18; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v11 import construire as build,lancer
CLE='e00656'
SCENE='E00656'
ROW={'origin': 'E00656', 'entrance_id': '100656', 'model': 'Cite6', 'sx': '1.049444448', 'sy': '1.017421365', 'sz': '1.031034470', 'shell_width': '17.462755616', 'shell_depth': '10.557792968', 'ground_storey_height': '4.101225521', 'upper_storey_height': '3.164180444', 'storeys': '2', 'door_width': '2.371744453', 'door_height': '2.789769382', 'door_local_x': '0.000000000', 'threshold_x': '2774.456672363', 'threshold_z': '1446.127885437', 'outward_x': '0.433187233', 'outward_z': '0.901303956'}
PROFILE=['Maison des tisserands de petits galons', 'Maison des tisserands de petits galons', 'habitants réparent liserés et bordures', 'galons_fins', 'textile', 'effets', 'cordes', '63503c', 'a48764', '6c8390', 'ded9ca', '504033', 'bench:shuttle:braidframe']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
