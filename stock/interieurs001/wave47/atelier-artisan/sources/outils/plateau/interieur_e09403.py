"""E09403 — Maison-atelier de montage des petits porte-linges à traverse double en arc ; invention non canonique, recette métier v47."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v47 import construire_candidat,run
ROW={'origin': 'E09403', 'entrance_id': '109403', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+05_+11', 'plan_x': '-1522.330000000', 'plan_z': '3264.580000000', 'game_x': '1311.670043945', 'game_y': '0.043679997', 'game_z': '3046.580078125', 'angle_rad': '2.865132504', 'sx': '1.282222225', 'sy': '1.165989161', 'sz': '0.909482783', 'threshold_x': '1310.399029160', 'threshold_z': '3042.100346375', 'outward_x': '-0.272951932', 'outward_z': '-0.962027673', 'shell_width': '21.336177828', 'shell_depth': '9.313103702', 'ground_storey_height': '4.187067075', 'upper_storey_height': '3.626226289', 'storeys': '3', 'door_width': '2.897822229', 'door_height': '3.197142278', 'door_local_x': '0.000000000', 'door_local_z': '4.656551851', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=388
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
