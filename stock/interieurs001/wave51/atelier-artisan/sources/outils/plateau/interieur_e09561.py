"""E09561 — Maison-atelier de maquettes de kiosques à toit à quatre pentes ; invention non canonique, recette métier v51."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v51 import construire_candidat,run
ROW={'origin': 'E09561', 'entrance_id': '109561', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+20_+11', 'plan_x': '2471.580000000', 'plan_z': '3285.670000000', 'game_x': '5305.580078125', 'game_y': '0.010000000', 'game_z': '3067.669921875', 'angle_rad': '0.641757543', 'sx': '0.740000020', 'sy': '1.051654696', 'sz': '1.266379314', 'threshold_x': '5301.698810730', 'threshold_z': '3072.863786621', 'outward_x': '-0.598604236', 'outward_z': '0.801044923', 'shell_width': '12.313600328', 'shell_depth': '12.967724178', 'ground_storey_height': '4.026785833', 'upper_storey_height': '3.270646106', 'storeys': '2', 'door_width': '1.672400045', 'door_height': '2.883637178', 'door_local_x': '0.000000000', 'door_local_z': '6.483862089', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=330
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
