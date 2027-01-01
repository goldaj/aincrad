"""Original non-canonical reserved interior wave37; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02274'
SCENE='E02274'
ROW={'origin': 'E02274', 'entrance_id': '102274', 'model': 'Cite7', 'sx': '0.944999986', 'sy': '1.039679766', 'sz': '0.820689683', 'shell_width': '15.724799773', 'shell_depth': '8.403862351', 'ground_storey_height': '3.733490039', 'upper_storey_height': '3.233404071', 'storeys': '3', 'door_width': '2.135699969', 'door_height': '2.850801918', 'door_local_x': '0.000000000', 'threshold_x': '2318.057006683', 'threshold_z': '1808.810347900', 'outward_x': '-0.519519106', 'outward_z': '0.854458834'}
PROFILE=['Cercle des cordons de métier', 'Cercle des cordons de métier', 'occupants partagent textile et formes', 'cercle_des_cordons_de_métier', 'textile', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:braidframe:comb']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
