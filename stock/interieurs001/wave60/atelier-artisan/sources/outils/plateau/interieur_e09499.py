"""E09499 — Maison-atelier de porte-linges à tablette basse et barre haute ; invention non canonique, recette métier v60."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v60 import construire_candidat,run
ROW={'origin': 'E09499', 'entrance_id': '109499', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+09_+11', 'plan_x': '-502.280000000', 'plan_z': '3278.850000000', 'game_x': '2331.719970703', 'game_y': '0.020000000', 'game_z': '3060.850097656', 'angle_rad': '0.398284137', 'sx': '0.874999969', 'sy': '1.066753030', 'sz': '1.074137941', 'threshold_x': '2329.587025757', 'threshold_z': '3065.919219360', 'outward_x': '-0.387837356', 'outward_z': '0.921727826', 'shell_width': '14.559999484', 'shell_depth': '10.999172513', 'ground_storey_height': '3.986456072', 'upper_storey_height': '3.317601923', 'storeys': '3', 'door_width': '1.977499930', 'door_height': '2.925036808', 'door_local_x': '0.000000000', 'door_local_z': '5.499586257', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=387
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
