"""E07910 — Maison-atelier de jardinières à casiers en trois bandes ; invention non canonique, recette métier v66."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v66 import construire_candidat,run
ROW={'origin': 'E07910', 'entrance_id': '107910', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+02_+10', 'plan_x': '-2142.510000000', 'plan_z': '3025.040000000', 'game_x': '691.489990234', 'game_y': '0.340000004', 'game_z': '2807.040039062', 'angle_rad': '3.093596099', 'sx': '1.416666700', 'sy': '1.062190771', 'sz': '1.255172433', 'threshold_x': '691.181659622', 'threshold_z': '2800.620957031', 'outward_x': '-0.047978128', 'outward_z': '-0.998848386', 'shell_width': '23.573333893', 'shell_depth': '12.852965711', 'ground_storey_height': '3.814327059', 'upper_storey_height': '3.303413298', 'storeys': '3', 'door_width': '3.201666743', 'door_height': '2.912527094', 'door_local_x': '0.000000000', 'door_local_z': '6.426482855', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=218
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
