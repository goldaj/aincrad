"""Original non-canonical reserved interior wave38; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02834'
SCENE='E02834'
ROW={'origin': 'E02834', 'entrance_id': '102834', 'model': 'Cite0', 'sx': '1.135000025', 'sy': '1.068521261', 'sz': '1.075862101', 'shell_width': '18.886400410', 'shell_depth': '11.016827913', 'ground_storey_height': '4.091367909', 'upper_storey_height': '3.323101122', 'storeys': '2', 'door_width': '2.565100056', 'door_height': '2.929885298', 'door_local_x': '0.000000000', 'threshold_x': '2022.021281891', 'threshold_z': '1914.597249146', 'outward_x': '-0.261178463', 'outward_z': '0.965290532'}
PROFILE=['Cercle des tiroirs de couture', 'Cercle des tiroirs de couture', 'occupants partagent textile et souvenirs', 'cercle_des_tiroirs_de_couture', 'textile', 'effets', 'souvenirs', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:sewingbox:memorybox']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
