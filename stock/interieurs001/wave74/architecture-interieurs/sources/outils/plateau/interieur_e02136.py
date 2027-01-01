"""Original non-canonical reserved interior wave74; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02136'
SCENE='E02136'
ROW={'origin': 'E02136', 'entrance_id': '102136', 'model': 'Cite1', 'sx': '0.958888904', 'sy': '1.076720953', 'sz': '1.040517253', 'shell_width': '15.955911356', 'shell_depth': '10.654896671', 'ground_storey_height': '4.023706201', 'upper_storey_height': '3.348602164', 'storeys': '3', 'door_width': '2.167088922', 'door_height': '2.952368853', 'door_local_x': '0.000000000', 'threshold_x': '3094.213154297', 'threshold_z': '1775.033038940', 'outward_x': '0.544931748', 'outward_z': '-0.838480406'}
PROFILE=['Maison des cloches de serre de démonstration', 'Maison des cloches de serre de démonstration', 'occupants partagent formes et herbier', 'maison_des_cloches_de_serre_de_démonstration', 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:bell:herbariumopen']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
