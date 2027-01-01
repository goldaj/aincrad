"""Original non-canonical reserved interior wave27; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04336'
SCENE='E04336'
ROW={'origin': 'E04336', 'entrance_id': '104336', 'model': 'Cite8', 'sx': '0.734444419', 'sy': '1.036692381', 'sz': '0.983620701', 'shell_width': '12.221155129', 'shell_depth': '10.072275974', 'ground_storey_height': '3.969495126', 'upper_storey_height': '3.224113305', 'storeys': '2', 'door_width': '1.659844386', 'door_height': '2.842610508', 'door_local_x': '0.000000000', 'threshold_x': '2402.573720093', 'threshold_z': '2212.195167236', 'outward_x': '-0.559192920', 'outward_z': '0.829037561'}
PROFILE=['Salle des repères des balcons fleuris', 'Salle des repères des balcons fleuris', 'occupants partagent herbier et maquette', 'repères_des_balcons_fleuris', 'herbier', 'effets', 'maquette', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:gardenlabel:planter']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
