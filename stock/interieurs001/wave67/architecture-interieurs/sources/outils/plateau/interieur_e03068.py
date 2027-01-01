"""Original non-canonical reserved interior wave67; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03068'
SCENE='E03068'
ROW={'origin': 'E03068', 'entrance_id': '103068', 'model': 'Cite4', 'sx': '0.951666659', 'sy': '1.015873909', 'sz': '1.084482757', 'shell_width': '15.835733200', 'shell_depth': '11.105103427', 'ground_storey_height': '3.889781198', 'upper_storey_height': '3.159367857', 'storeys': '2', 'door_width': '2.150766649', 'door_height': '2.785526258', 'door_local_x': '0.000000000', 'threshold_x': '3440.516421661', 'threshold_z': '1960.042615967', 'outward_x': '0.265892627', 'outward_z': '0.964002651'}
PROFILE=['Atelier des peignes de jeunes teinturiers', 'Atelier des peignes de jeunes teinturiers', 'occupants partagent formes et graphique', 'atelier_des_peignes_de_jeunes_teinturiers', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'framed:comb:bell']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
