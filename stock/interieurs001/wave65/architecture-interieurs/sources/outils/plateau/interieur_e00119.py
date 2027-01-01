"""Original non-canonical reserved interior wave65; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00119'
SCENE='E00119'
ROW={'origin': 'E00119', 'entrance_id': '100119', 'model': 'Cite0', 'sx': '1.111666716', 'sy': '1.058375597', 'sz': '0.993103465', 'shell_width': '18.498134148', 'shell_depth': '10.169379481', 'ground_storey_height': '4.052520161', 'upper_storey_height': '3.291548107', 'storeys': '2', 'door_width': '2.512366777', 'door_height': '2.902065887', 'door_local_x': '0.000000000', 'threshold_x': '2579.812825012', 'threshold_z': '1262.363667908', 'outward_x': '-0.327877505', 'outward_z': '0.944720245'}
PROFILE=['Maison des registres des prêts de matériel de peinture', 'Maison des registres des prêts de matériel de peinture', 'occupants partagent lettres et graphique', 'maison_des_registres_des_prêts_de_matériel_de_peinture', 'lettres', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:ledgeropen:pigmenttray']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
