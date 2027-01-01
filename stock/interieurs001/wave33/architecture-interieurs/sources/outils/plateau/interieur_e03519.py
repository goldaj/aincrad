"""Original non-canonical reserved interior wave33; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03519'
SCENE='E03519'
ROW={'origin': 'E03519', 'entrance_id': '103519', 'model': 'Cite2', 'sx': '0.725555568', 'sy': '1.034788370', 'sz': '1.260344773', 'shell_width': '12.073244657', 'shell_depth': '12.905930472', 'ground_storey_height': '4.171231920', 'upper_storey_height': '3.218191831', 'storeys': '2', 'door_width': '1.639755584', 'door_height': '2.837389711', 'door_local_x': '0.000000000', 'threshold_x': '1418.957262573', 'threshold_z': '2041.940029297', 'outward_x': '0.431928350', 'outward_z': '-0.901907922'}
PROFILE=['Cercle des notes de couture', 'Cercle des notes de couture', 'occupants partagent textile et lettres', 'cercle_des_notes_de_couture', 'textile', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:sewingbox:writingcase']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
