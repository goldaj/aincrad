"""Original non-canonical reserved interior wave18; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v11 import construire as build,lancer
CLE='e03417'
SCENE='E03417'
ROW={'origin': 'E03417', 'entrance_id': '103417', 'model': 'Cite4', 'sx': '0.808888893', 'sy': '1.063418388', 'sz': '0.937931025', 'shell_width': '13.459911178', 'shell_depth': '9.604413697', 'ground_storey_height': '4.071829009', 'upper_storey_height': '3.307231188', 'storeys': '2', 'door_width': '1.828088898', 'door_height': '2.915893221', 'door_local_x': '0.000000000', 'threshold_x': '3966.400426788', 'threshold_z': '2019.755755310', 'outward_x': '0.297874747', 'outward_z': '-0.954604963'}
PROFILE=['Salle des pratiques de couture', 'Salle des pratiques de couture', 'apprentis apprennent réparation simple', 'couture_partage', 'textile', 'effets', 'cordes', '594739', '9b826b', '8a815f', 'e8e0d2', '44372c', 'bench:sewingbox:measure']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
