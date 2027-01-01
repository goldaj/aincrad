"""E08626 — Maison-atelier de présentation des petits plats à roulés et coupe ; invention non canonique, recette métier v46."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v46 import construire_candidat,run
ROW={'origin': 'E08626', 'entrance_id': '108626', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+11', 'plan_x': '-1429.990000000', 'plan_z': '3150.240000000', 'game_x': '1404.010009766', 'game_y': '0.189999998', 'game_z': '2932.239990234', 'angle_rad': '-0.332485226', 'sx': '1.084444431', 'sy': '1.040019035', 'sz': '1.231034528', 'threshold_x': '1406.067232056', 'threshold_z': '2938.197703247', 'outward_x': '0.326393155', 'outward_z': '0.945234103', 'shell_width': '18.045155337', 'shell_depth': '12.605793572', 'ground_storey_height': '3.982232886', 'upper_storey_height': '3.234459200', 'storeys': '2', 'door_width': '2.450844415', 'door_height': '2.851732195', 'door_local_x': '0.000000000', 'door_local_z': '6.302896786', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=310
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
