"""Original non-canonical reserved interior wave29; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02956'
SCENE='E02956'
ROW={'origin': 'E02956', 'entrance_id': '102956', 'model': 'Cite7', 'sx': '0.968333319', 'sy': '1.029185414', 'sz': '0.820689631', 'shell_width': '16.113066423', 'shell_depth': '8.403861822', 'ground_storey_height': '3.695804823', 'upper_storey_height': '3.200766639', 'storeys': '3', 'door_width': '2.188433300', 'door_height': '2.822026406', 'door_local_x': '0.000000000', 'threshold_x': '1115.659300804', 'threshold_z': '1927.178074036', 'outward_x': '-0.000174533', 'outward_z': '-0.999999985'}
PROFILE=['Maison des recueils de feuilles', 'Maison des recueils de feuilles', 'occupants partagent volumes et herbier', 'maison_des_recueils_de_feuilles', 'volumes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:herbariumopen:ledgeropen']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
