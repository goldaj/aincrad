"""E09232 — Atelier des petits rosetons en terre cuite ; invention non canonique, recette métier v14."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v14 import construire_candidat,run
ROW={'origin': 'E09232', 'entrance_id': '109232', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+01_+11', 'plan_x': '-2452.790000000', 'plan_z': '3241.320000000', 'game_x': '381.209991455', 'game_y': '0.070000000', 'game_z': '3023.320068359', 'angle_rad': '-2.849948117', 'sx': '1.289444418', 'sy': '0.992006838', 'sz': '1.216379260', 'threshold_x': '383.000674286', 'threshold_z': '3017.355194702', 'outward_x': '0.287527704', 'outward_z': '-0.957772321', 'shell_width': '21.456355112', 'shell_depth': '12.455723624', 'ground_storey_height': '3.798394184', 'upper_storey_height': '3.085141267', 'storeys': '2', 'door_width': '2.914144384', 'door_height': '2.720082751', 'door_local_x': '0.000000000', 'door_local_z': '6.227861812', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=292
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
