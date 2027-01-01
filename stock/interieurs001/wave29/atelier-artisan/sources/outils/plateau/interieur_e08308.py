"""E08308 — Maison-atelier de préparation des galettes à lisière ; invention non canonique, recette métier v29."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v29 import construire_candidat,run
ROW={'origin': 'E08308', 'entrance_id': '108308', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+20_+11', 'plan_x': '2497.330000000', 'plan_z': '3098.570000000', 'game_x': '5331.330078125', 'game_y': '0.250000000', 'game_z': '2880.570068359', 'angle_rad': '0.586954216', 'sx': '0.729444449', 'sy': '0.971312046', 'sz': '1.078448289', 'threshold_x': '5328.272033081', 'threshold_z': '2885.167571716', 'outward_x': '-0.553827580', 'outward_z': '0.832631378', 'shell_width': '12.137955628', 'shell_depth': '11.043310483', 'ground_storey_height': '3.915358858', 'upper_storey_height': '3.020780463', 'storeys': '2', 'door_width': '1.648544454', 'door_height': '2.663337630', 'door_local_x': '0.000000000', 'door_local_z': '5.521655242', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=272
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
