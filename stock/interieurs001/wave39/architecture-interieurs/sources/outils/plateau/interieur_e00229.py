"""Original non-canonical reserved interior wave39; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00229'
SCENE='E00229'
ROW={'origin': 'E00229', 'entrance_id': '100229', 'model': 'Cite3', 'sx': '0.896111115', 'sy': '0.951068163', 'sz': '1.218965525', 'shell_width': '14.911288961', 'shell_depth': '12.482206981', 'ground_storey_height': '3.415285773', 'upper_storey_height': '2.957821987', 'storeys': '3', 'door_width': '2.025211121', 'door_height': '2.607828903', 'door_local_x': '0.000000000', 'threshold_x': '2252.726148682', 'threshold_z': '1299.071897583', 'outward_x': '0.585806685', 'outward_z': '-0.810450818'}
PROFILE=['Maison des copistes de recettes', 'Maison des copistes de recettes', 'occupants partagent lettres et formes', 'maison_des_copistes_de_recettes', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:writingcase:measure']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
