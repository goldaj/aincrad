"""Original non-canonical reserved interior wave74; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01616'
SCENE='E01616'
ROW={'origin': 'E01616', 'entrance_id': '101616', 'model': 'Cite3', 'sx': '0.831666696', 'sy': '1.020268798', 'sz': '0.845689647', 'shell_width': '13.838933817', 'shell_depth': '8.659861982', 'ground_storey_height': '3.663785253', 'upper_storey_height': '3.173035961', 'storeys': '3', 'door_width': '1.879566732', 'door_height': '2.797577044', 'door_local_x': '0.000000000', 'threshold_x': '2803.364212723', 'threshold_z': '1673.349009399', 'outward_x': '-0.259998945', 'outward_z': '-0.965608900'}
PROFILE=['Maison des architectes de jardins botaniques', 'Maison des architectes de jardins botaniques', 'occupants partagent formes et herbier', 'maison_des_architectes_de_jardins_botaniques', 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:modelarch:herbariumopen']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
