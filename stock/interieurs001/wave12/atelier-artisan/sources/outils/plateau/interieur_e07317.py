"""E07317 — Atelier des supports végétaux en bois ; invention non canonique, recette métier v12."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v12 import construire_candidat,run
ROW={'origin': 'E07317', 'entrance_id': '107317', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+09_+10', 'plan_x': '-405.520000000', 'plan_z': '2918.020000000', 'game_x': '2428.479980469', 'game_y': '0.469999999', 'game_z': '2700.020019531', 'angle_rad': '0.347669573', 'sx': '1.007222228', 'sy': '1.087033629', 'sz': '1.237068985', 'threshold_x': '2426.322008057', 'threshold_z': '2705.974857178', 'outward_x': '-0.340707739', 'outward_z': '0.940169260', 'shell_width': '16.760177873', 'shell_depth': '12.667586404', 'ground_storey_height': '3.903537763', 'upper_storey_height': '3.380674587', 'storeys': '3', 'door_width': '2.276322235', 'door_height': '2.980646212', 'door_local_x': '0.000000000', 'door_local_z': '6.333793202', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=218
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
