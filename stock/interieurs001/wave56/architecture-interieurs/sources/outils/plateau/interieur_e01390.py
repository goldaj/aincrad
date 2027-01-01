"""Original non-canonical reserved interior wave56; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01390'
SCENE='E01390'
ROW={'origin': 'E01390', 'entrance_id': '101390', 'model': 'Cite2', 'sx': '1.151111093', 'sy': '0.979723275', 'sz': '1.061206878', 'shell_width': '19.154488583', 'shell_depth': '10.866758432', 'ground_storey_height': '3.949264520', 'upper_storey_height': '3.046939384', 'storeys': '2', 'door_width': '2.601511070', 'door_height': '2.686401219', 'door_local_x': '0.000000000', 'threshold_x': '4320.965036621', 'threshold_z': '1624.169055786', 'outward_x': '0.354291053', 'outward_z': '-0.935135204'}
PROFILE=['Bureau des parcours des cours ombragées', 'Bureau des parcours des cours ombragées', 'occupants partagent carte et herbier', 'bureau_des_parcours_des_cours_ombragées', 'carte', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:routeboard:planter']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
