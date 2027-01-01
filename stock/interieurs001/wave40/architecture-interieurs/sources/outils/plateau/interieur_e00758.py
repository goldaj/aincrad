"""Original non-canonical reserved interior wave40; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00758'
SCENE='E00758'
ROW={'origin': 'E00758', 'entrance_id': '100758', 'model': 'Cite10', 'sx': '0.946666668', 'sy': '1.002913833', 'sz': '1.216379312', 'shell_width': '15.752533354', 'shell_depth': '12.455724152', 'ground_storey_height': '4.042745659', 'upper_storey_height': '3.119062020', 'storeys': '2', 'door_width': '2.139466669', 'door_height': '2.749989729', 'door_local_x': '0.000000000', 'threshold_x': '2276.457469788', 'threshold_z': '1474.525278625', 'outward_x': '-0.570426902', 'outward_z': '0.821348373'}
PROFILE=['Bureau des lettres de guilde', 'Bureau des lettres de guilde', 'occupants partagent lettres et carte', 'bureau_des_lettres_de_guilde', 'lettres', 'effets', 'carte', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:ledgeropen:quillstand']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
