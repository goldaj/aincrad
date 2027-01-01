"""E06750 — Maison-atelier de montage des petites pelotes de laine avec cadre double ; invention non canonique, recette métier v34."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v34 import construire_candidat,run
ROW={'origin': 'E06750', 'entrance_id': '106750', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+09_+10', 'plan_x': '-367.340000000', 'plan_z': '2818.820000000', 'game_x': '2466.659912109', 'game_y': '0.599999964', 'game_z': '2600.820068359', 'angle_rad': '0.623606130', 'sx': '1.377777832', 'sy': '1.101079583', 'sz': '0.878448297', 'threshold_x': '2464.033432922', 'threshold_z': '2604.471165466', 'outward_x': '-0.583966328', 'outward_z': '0.811777881', 'shell_width': '22.926223117', 'shell_depth': '8.995310557', 'ground_storey_height': '4.114734402', 'upper_storey_height': '3.424357504', 'storeys': '3', 'door_width': '3.113777899', 'door_height': '3.019160217', 'door_local_x': '0.000000000', 'door_local_z': '4.497655278', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=178
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
