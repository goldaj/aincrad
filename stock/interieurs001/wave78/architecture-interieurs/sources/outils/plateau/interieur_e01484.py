"""Original non-canonical reserved interior wave78; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01484'
SCENE='E01484'
ROW={'origin': 'E01484', 'entrance_id': '101484', 'model': 'Cite11', 'sx': '1.203333269', 'sy': '1.060855508', 'sz': '0.989655176', 'shell_width': '20.023465596', 'shell_depth': '10.134068998', 'ground_storey_height': '3.809532129', 'upper_storey_height': '3.299260629', 'storeys': '3', 'door_width': '2.719533188', 'door_height': '2.908865803', 'door_local_x': '0.000000000', 'threshold_x': '1757.598063049', 'threshold_z': '1645.246052246', 'outward_x': '-0.454301492', 'outward_z': '-0.890847997'}
PROFILE=['Bureau des pesées des instruments de ménage', 'Bureau des pesées des instruments de ménage', 'occupants partagent formes et graphique', 'bureau_des_pesées_des_instruments_de_ménage', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'framed:scale:slate']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
