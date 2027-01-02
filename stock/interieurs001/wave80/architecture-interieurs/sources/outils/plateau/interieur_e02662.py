"""Original non-canonical reserved interior wave80; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02662'
SCENE='E02662'
ROW={'origin': 'E02662', 'entrance_id': '102662', 'model': 'Cite7', 'sx': '0.753888898', 'sy': '1.058954358', 'sz': '0.838793113', 'shell_width': '12.544711264', 'shell_depth': '8.589241481', 'ground_storey_height': '3.802705100', 'upper_storey_height': '3.293348054', 'storeys': '3', 'door_width': '1.703788910', 'door_height': '2.903652850', 'door_local_x': '0.000000000', 'threshold_x': '1323.442956238', 'threshold_z': '1881.084850159', 'outward_x': '-0.690882401', 'outward_z': '0.722967155'}
PROFILE=['Maison des registres de modèles de peignes', 'Maison des registres de modèles de peignes', 'occupants partagent lettres et formes', 'maison_des_registres_de_modèles_de_peignes', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'framed:ledgeropen:comb']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
