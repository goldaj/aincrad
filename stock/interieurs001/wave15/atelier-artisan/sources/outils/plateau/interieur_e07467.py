"""E07467 — Atelier des caisses de plantes séchées ; invention non canonique, recette métier v15."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v15 import construire_candidat,run
ROW={'origin': 'E07467', 'entrance_id': '107467', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+18_+10', 'plan_x': '1974.800000000', 'plan_z': '2942.650000000', 'game_x': '4808.799804688', 'game_y': '0.441399992', 'game_z': '2724.649902344', 'angle_rad': '0.275412944', 'sx': '0.892222236', 'sy': '0.997835219', 'sz': '1.151724100', 'threshold_x': '4807.196195679', 'threshold_z': '2730.324495850', 'outward_x': '-0.271944341', 'outward_z': '0.962312982', 'shell_width': '14.846578002', 'shell_depth': '11.793654787', 'ground_storey_height': '3.583226271', 'upper_storey_height': '3.103267531', 'storeys': '3', 'door_width': '2.016422253', 'door_height': '2.736064170', 'door_local_x': '0.000000000', 'door_local_z': '5.896827394', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=282
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
