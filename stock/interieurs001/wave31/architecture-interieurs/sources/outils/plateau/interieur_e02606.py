"""Original non-canonical reserved interior wave31; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02606'
SCENE='E02606'
ROW={'origin': 'E02606', 'entrance_id': '102606', 'model': 'Cite7', 'sx': '1.158333357', 'sy': '1.113685727', 'sz': '1.250862019', 'shell_width': '19.274667064', 'shell_depth': '12.808827078', 'ground_storey_height': '3.999245446', 'upper_storey_height': '3.463562611', 'storeys': '3', 'door_width': '2.617833387', 'door_height': '3.053726264', 'door_local_x': '0.000000000', 'threshold_x': '2909.278347092', 'threshold_z': '1873.050486450', 'outward_x': '0.116844072', 'outward_z': '0.993150272'}
PROFILE=['Cercle des dessins de passerelles', 'Cercle des dessins de passerelles', 'occupants partagent maquette et graphique', 'cercle_des_dessins_de_passerelles', 'maquette', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'counter:bridge:slate']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
