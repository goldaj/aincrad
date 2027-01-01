"""Original non-canonical reserved interior wave63; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01922'
SCENE='E01922'
ROW={'origin': 'E01922', 'entrance_id': '101922', 'model': 'Cite3', 'sx': '1.336111101', 'sy': '1.044977665', 'sz': '1.005172389', 'shell_width': '22.232888713', 'shell_depth': '10.292965267', 'ground_storey_height': '3.752514795', 'upper_storey_height': '3.249880538', 'storeys': '3', 'door_width': '3.019611087', 'door_height': '2.865328757', 'door_local_x': '0.000000000', 'threshold_x': '2137.467355042', 'threshold_z': '1743.416589966', 'outward_x': '-0.562083369', 'outward_z': '0.827080580'}
PROFILE=["Salle des maquettes de ponts de jardin d'automne", "Salle des maquettes de ponts de jardin d'automne", 'occupants partagent carte et herbier', "salle_des_maquettes_de_ponts_de_jardin_d'automne", 'carte', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:bridge:planter']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
