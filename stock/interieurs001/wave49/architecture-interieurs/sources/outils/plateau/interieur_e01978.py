"""Original non-canonical reserved interior wave49; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01978'
SCENE='E01978'
ROW={'origin': 'E01978', 'entrance_id': '101978', 'model': 'Cite0', 'sx': '1.420000022', 'sy': '0.969891191', 'sz': '0.961206875', 'shell_width': '23.628800364', 'shell_depth': '9.842758399', 'ground_storey_height': '3.713713369', 'upper_storey_height': '3.016361603', 'storeys': '2', 'door_width': '3.209200049', 'door_height': '2.659441644', 'door_local_x': '0.000000000', 'threshold_x': '1324.864517822', 'threshold_z': '1746.827227173', 'outward_x': '0.687721277', 'outward_z': '-0.725974824'}
PROFILE=['Atelier des bords de tentures', 'Atelier des bords de tentures', 'occupants partagent formes et graphique', 'atelier_des_bords_de_tentures', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:braidframe:moulding']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
