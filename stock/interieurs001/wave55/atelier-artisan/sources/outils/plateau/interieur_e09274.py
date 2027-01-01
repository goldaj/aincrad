"""E09274 — Maison-atelier de figurines de lièvres dressés ; invention non canonique, recette métier v55."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v55 import construire_candidat,run
ROW={'origin': 'E09274', 'entrance_id': '109274', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+14_+11', 'plan_x': '929.160000000', 'plan_z': '3247.290000000', 'game_x': '3763.159912109', 'game_y': '0.059999999', 'game_z': '3029.290039062', 'angle_rad': '-0.600218732', 'sx': '1.178333337', 'sy': '1.093583345', 'sz': '0.866379312', 'threshold_x': '3765.665388947', 'threshold_z': '3032.950566101', 'outward_x': '0.564822987', 'outward_z': '0.825212090', 'shell_width': '19.607466734', 'shell_depth': '8.871724157', 'ground_storey_height': '3.927057793', 'upper_storey_height': '3.401044204', 'storeys': '3', 'door_width': '2.663033342', 'door_height': '2.998605533', 'door_local_x': '0.000000000', 'door_local_z': '4.435862079', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=312
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
