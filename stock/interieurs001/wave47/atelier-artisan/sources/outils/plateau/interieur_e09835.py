"""E09835 — Maison-atelier de fabrication des petites maquettes de balustrade à deux niveaux ; invention non canonique, recette métier v47."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v47 import construire_candidat,run
ROW={'origin': 'E09835', 'entrance_id': '109835', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+21_+12', 'plan_x': '2561.110000000', 'plan_z': '3328.100000000', 'game_x': '5395.109863281', 'game_y': '-0.039999999', 'game_z': '3110.100097656', 'angle_rad': '0.610865266', 'sx': '0.962777767', 'sy': '0.995306551', 'sz': '0.942241400', 'threshold_x': '5392.342772217', 'threshold_z': '3114.051913147', 'outward_x': '-0.573576459', 'outward_z': '0.819152028', 'shell_width': '16.020622045', 'shell_depth': '9.648551939', 'ground_storey_height': '3.811028786', 'upper_storey_height': '3.095403375', 'storeys': '2', 'door_width': '2.175877754', 'door_height': '2.729130564', 'door_local_x': '0.000000000', 'door_local_z': '4.824275970', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=357
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
