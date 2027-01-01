"""E08073 — Maison-atelier de montage des porte-cartes à cadre incliné ; invention non canonique, recette métier v35."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v35 import construire_candidat,run
ROW={'origin': 'E08073', 'entrance_id': '108073', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+11', 'plan_x': '2007.250000000', 'plan_z': '3056.670000000', 'game_x': '4841.250000000', 'game_y': '0.299999982', 'game_z': '2838.669921875', 'angle_rad': '0.405614528', 'sx': '1.054444441', 'sy': '1.022138119', 'sz': '0.835344812', 'threshold_x': '4839.562380066', 'threshold_z': '2842.599854736', 'outward_x': '-0.394583500', 'outward_z': '0.918860088', 'shell_width': '17.545955498', 'shell_depth': '8.553930871', 'ground_storey_height': '3.913766857', 'upper_storey_height': '3.178849549', 'storeys': '2', 'door_width': '2.383044437', 'door_height': '2.802702722', 'door_local_x': '0.000000000', 'door_local_z': '4.276965435', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=176
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
