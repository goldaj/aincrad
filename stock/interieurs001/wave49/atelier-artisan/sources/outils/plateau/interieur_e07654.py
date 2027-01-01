"""E07654 — Maison-atelier de préparation des plis à rabats en croix ; invention non canonique, recette métier v49."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v49 import construire_candidat,run
ROW={'origin': 'E07654', 'entrance_id': '107654', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+15_+10', 'plan_x': '1204.050000000', 'plan_z': '2976.640000000', 'game_x': '4038.050048828', 'game_y': '0.399999976', 'game_z': '2758.639892578', 'angle_rad': '2.986607419', 'sx': '0.828888913', 'sy': '1.074388266', 'sz': '1.261206881', 'threshold_x': '4037.053252182', 'threshold_z': '2752.259912720', 'outward_x': '-0.154365511', 'outward_z': '-0.988013810', 'shell_width': '13.792711509', 'shell_depth': '12.914758464', 'ground_storey_height': '4.113832669', 'upper_storey_height': '3.341347506', 'storeys': '2', 'door_width': '1.873288943', 'door_height': '2.945972624', 'door_local_x': '0.000000000', 'door_local_z': '6.457379232', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=231
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
