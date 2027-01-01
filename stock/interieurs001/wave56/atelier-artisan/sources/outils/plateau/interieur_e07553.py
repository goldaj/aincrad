"""E07553 — Maison-atelier de pots à fleur en tige courbe double ; invention non canonique, recette métier v56."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v56 import construire_candidat,run
ROW={'origin': 'E07553', 'entrance_id': '107553', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+10', 'plan_x': '-1736.790000000', 'plan_z': '2957.600000000', 'game_x': '1097.209960938', 'game_y': '0.419999987', 'game_z': '2739.600097656', 'angle_rad': '0.656243805', 'sx': '1.254444413', 'sy': '0.978886664', 'sz': '1.031034503', 'threshold_x': '1093.989067688', 'threshold_z': '2743.782512817', 'outward_x': '-0.610145169', 'outward_z': '0.792289640', 'shell_width': '20.873955025', 'shell_depth': '10.557793312', 'ground_storey_height': '3.515182010', 'upper_storey_height': '3.044337525', 'storeys': '3', 'door_width': '2.835044372', 'door_height': '2.684107232', 'door_local_x': '0.000000000', 'door_local_z': '5.278896656', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=260
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
