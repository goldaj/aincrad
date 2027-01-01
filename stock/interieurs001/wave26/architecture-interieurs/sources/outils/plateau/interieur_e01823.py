"""Original non-canonical reserved interior wave26; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01823'
SCENE='E01823'
ROW={'origin': 'E01823', 'entrance_id': '101823', 'model': 'Cite3', 'sx': '1.136111055', 'sy': '1.120248675', 'sz': '1.098275884', 'shell_width': '18.904887949', 'shell_depth': '11.246345050', 'ground_storey_height': '4.022812993', 'upper_storey_height': '3.483973380', 'storeys': '3', 'door_width': '2.567610983', 'door_height': '3.071721868', 'door_local_x': '0.000000000', 'threshold_x': '3586.798358154', 'threshold_z': '1709.712020874', 'outward_x': '-0.233275651', 'outward_z': '-0.972410649'}
PROFILE=['Atelier des échantillons de bois ouvragé', 'Atelier des échantillons de bois ouvragé', 'occupants partagent formes et maquette', 'échantillons_de_bois_ouvragé', 'formes', 'effets', 'maquette', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:moulding:modelarch']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
