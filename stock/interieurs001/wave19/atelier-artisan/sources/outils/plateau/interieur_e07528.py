"""E07528 — Atelier des carnets à charnière de fil ; invention non canonique, recette métier v19."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v19 import construire_candidat,run
ROW={'origin': 'E07528', 'entrance_id': '107528', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+01_+10', 'plan_x': '-2445.000000000', 'plan_z': '2953.240000000', 'game_x': '389.000000000', 'game_y': '0.429039985', 'game_z': '2735.239990234', 'angle_rad': '0.222354947', 'sx': '1.043888875', 'sy': '1.151310563', 'sz': '1.131896611', 'threshold_x': '387.721976395', 'threshold_z': '2740.892625122', 'outward_x': '-0.220527203', 'outward_z': '0.975380825', 'shell_width': '17.370310883', 'shell_depth': '11.590621296', 'ground_storey_height': '4.134356232', 'upper_storey_height': '3.580575851', 'storeys': '3', 'door_width': '2.359188858', 'door_height': '3.156893564', 'door_local_x': '0.000000000', 'door_local_z': '5.795310648', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=191
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
