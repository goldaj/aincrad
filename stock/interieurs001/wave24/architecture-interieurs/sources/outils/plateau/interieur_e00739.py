"""Original non-canonical reserved interior wave24; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00739'
SCENE='E00739'
ROW={'origin': 'E00739', 'entrance_id': '100739', 'model': 'Cite8', 'sx': '1.249999957', 'sy': '1.016595960', 'sz': '0.824137951', 'shell_width': '20.799999288', 'shell_depth': '8.439172623', 'ground_storey_height': '3.892545930', 'upper_storey_height': '3.161613435', 'storeys': '2', 'door_width': '2.824999903', 'door_height': '2.787506121', 'door_local_x': '0.000000000', 'threshold_x': '1997.401558990', 'threshold_z': '1469.101626282', 'outward_x': '-0.568418284', 'outward_z': '0.822739725'}
PROFILE=['Atelier des petits motifs de bois et toile', 'Atelier des petits motifs de bois et toile', 'artisans préparent échantillons de décoration', 'motifs_bois_toile', 'textile', 'effets', 'formes', '574b41', '988776', '627e78', 'e3dac6', '463b33', 'pairedplinth:weavepanel:tilemodel']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
