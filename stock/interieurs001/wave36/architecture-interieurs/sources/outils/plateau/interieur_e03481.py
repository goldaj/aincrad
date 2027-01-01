"""Original non-canonical reserved interior wave36; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03481'
SCENE='E03481'
ROW={'origin': 'E03481', 'entrance_id': '103481', 'model': 'Cite10', 'sx': '0.748333313', 'sy': '0.917542696', 'sz': '1.250862098', 'shell_width': '12.452266325', 'shell_depth': '12.808827886', 'ground_storey_height': '3.698614608', 'upper_storey_height': '2.853557785', 'storeys': '2', 'door_width': '1.691233287', 'door_height': '2.515902072', 'door_local_x': '0.000000000', 'threshold_x': '3846.591483459', 'threshold_z': '2043.399677734', 'outward_x': '-0.294874301', 'outward_z': '0.955536052'}
PROFILE=['Maison des dessins de carreaux', 'Maison des dessins de carreaux', 'occupants partagent graphique et formes', 'maison_des_dessins_de_carreaux', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:tilemodel:candlestand']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
