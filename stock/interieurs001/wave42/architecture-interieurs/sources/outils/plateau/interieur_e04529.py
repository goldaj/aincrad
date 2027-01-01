"""Original non-canonical reserved interior wave42; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04529'
SCENE='E04529'
ROW={'origin': 'E04529', 'entrance_id': '104529', 'model': 'Cite9', 'sx': '0.768333341', 'sy': '1.109898686', 'sz': '0.924137931', 'shell_width': '12.785066787', 'shell_depth': '9.463172411', 'ground_storey_height': '4.147691391', 'upper_storey_height': '3.451784915', 'storeys': '3', 'door_width': '1.736433350', 'door_height': '3.043342198', 'door_local_x': '0.000000000', 'threshold_x': '749.303280334', 'threshold_z': '2235.379014587', 'outward_x': '0.550189292', 'outward_z': '-0.835039965'}
PROFILE=["Atelier des tablettes d'exercice", "Atelier des tablettes d'exercice", 'occupants partagent graphique et lettres', "atelier_des_tablettes_d'exercice", 'graphique', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:slate:writingcase']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
