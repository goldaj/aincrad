"""Original non-canonical reserved interior wave72; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00604'
SCENE='E00604'
ROW={'origin': 'E00604', 'entrance_id': '100604', 'model': 'Cite11', 'sx': '0.714999987', 'sy': '1.081882715', 'sz': '1.218103480', 'shell_width': '11.897599789', 'shell_depth': '12.473379639', 'ground_storey_height': '3.885040830', 'upper_storey_height': '3.364655244', 'storeys': '3', 'door_width': '1.615899971', 'door_height': '2.966522405', 'door_local_x': '0.000000000', 'threshold_x': '3224.635138550', 'threshold_z': '1419.112236328', 'outward_x': '0.111468930', 'outward_z': '-0.993767919'}
PROFILE=['Cabinet des peignes de porte à motif de jardin', 'Cabinet des peignes de porte à motif de jardin', 'occupants partagent formes et herbier', 'cabinet_des_peignes_de_porte_à_motif_de_jardin', 'formes', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:comb:gardenlabel']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
