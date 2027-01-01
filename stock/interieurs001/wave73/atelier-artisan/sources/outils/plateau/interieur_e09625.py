"""E09625 — Maison-atelier de plateaux de collation avec coupe et petit pot de miel ; invention non canonique, recette métier v73."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v73 import construire_candidat,run
ROW={'origin': 'E09625', 'entrance_id': '109625', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+18_+12', 'plan_x': '1983.990000000', 'plan_z': '3295.800000000', 'game_x': '4817.990234375', 'game_y': '0.000000000', 'game_z': '3077.800048828', 'angle_rad': '-0.425685806', 'sx': '0.785000031', 'sy': '1.017352223', 'sz': '0.832758636', 'threshold_x': '4819.750919952', 'threshold_z': '3081.683260193', 'outward_x': '0.412945480', 'outward_z': '0.910755747', 'shell_width': '13.062400521', 'shell_depth': '8.527448436', 'ground_storey_height': '3.653311834', 'upper_storey_height': '3.163965415', 'storeys': '3', 'door_width': '1.774100071', 'door_height': '2.789579797', 'door_local_x': '0.000000000', 'door_local_z': '4.263724218', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=330
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
