"""Original non-canonical reserved interior wave21; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03834'
SCENE='E03834'
ROW={'origin': 'E03834', 'entrance_id': '103834', 'model': 'Cite4', 'sx': '0.716666639', 'sy': '1.004529715', 'sz': '1.196551744', 'shell_width': '11.925332880', 'shell_depth': '12.252689862', 'ground_storey_height': '3.846344277', 'upper_storey_height': '3.124087412', 'storeys': '2', 'door_width': '1.619666605', 'door_height': '2.754420477', 'door_local_x': '0.000000000', 'threshold_x': '1808.096331024', 'threshold_z': '2112.444021606', 'outward_x': '-0.304199337', 'outward_z': '-0.952608400'}
PROFILE=['Salle du soin des étoffes', 'Salle du soin des étoffes', 'artisans enseignent trames et reprises', 'soin_etoffes', 'textile', 'effets', 'cordes', '63503c', 'a48764', '65766c', 'e5dcc9', '504033', 'bench:weavepanel:embroidery']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
