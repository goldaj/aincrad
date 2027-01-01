"""E07140 — Maison-atelier de tressage des rubans à boucle en huit ; invention non canonique, recette métier v46."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v46 import construire_candidat,run
ROW={'origin': 'E07140', 'entrance_id': '107140', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+16_+10', 'plan_x': '1461.230000000', 'plan_z': '2888.310000000', 'game_x': '4295.229980469', 'game_y': '0.509999990', 'game_z': '2670.310058594', 'angle_rad': '-0.302814631', 'sx': '0.856111142', 'sy': '1.084830761', 'sz': '0.902586235', 'threshold_x': '4296.608071442', 'threshold_z': '2674.721037903', 'outward_x': '0.298207953', 'outward_z': '0.954500926', 'shell_width': '14.245689409', 'shell_depth': '9.242483042', 'ground_storey_height': '3.895627263', 'upper_storey_height': '3.373823667', 'storeys': '3', 'door_width': '1.934811182', 'door_height': '2.974605947', 'door_local_x': '0.000000000', 'door_local_z': '4.621241521', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=180
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
