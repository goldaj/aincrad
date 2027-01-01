"""E09314 — Atelier des médaillons à motifs de spirale double ; invention non canonique, recette métier v19."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v19 import construire_candidat,run
ROW={'origin': 'E09314', 'entrance_id': '109314', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+11', 'plan_x': '-986.990000000', 'plan_z': '3252.880000000', 'game_x': '1847.010009766', 'game_y': '0.059999999', 'game_z': '3034.879882812', 'angle_rad': '-2.637367011', 'sx': '1.091111103', 'sy': '0.980528593', 'sz': '1.179310307', 'threshold_x': '1849.927179565', 'threshold_z': '3029.593258667', 'outward_x': '0.483129597', 'outward_z': '-0.875548852', 'shell_width': '18.156088754', 'shell_depth': '12.076137544', 'ground_storey_height': '3.664235352', 'upper_storey_height': '3.049443924', 'storeys': '3', 'door_width': '2.465911093', 'door_height': '2.688609402', 'door_local_x': '0.000000000', 'door_local_z': '6.038068772', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=277
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
