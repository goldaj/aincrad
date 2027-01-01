"""E08799 — Maison-atelier de petites housses à couture diagonale ; invention non canonique, recette métier v51."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v51 import construire_candidat,run
ROW={'origin': 'E08799', 'entrance_id': '108799', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+15_+11', 'plan_x': '1197.090000000', 'plan_z': '3176.880000000', 'game_x': '4031.090087891', 'game_y': '0.149999991', 'game_z': '2958.879882812', 'angle_rad': '-0.168598815', 'sx': '1.431666629', 'sy': '0.990221679', 'sz': '1.110344773', 'threshold_x': '4032.044031830', 'threshold_z': '2964.484240112', 'outward_x': '0.167801197', 'outward_z': '0.985820855', 'shell_width': '23.822932704', 'shell_depth': '11.369930481', 'ground_storey_height': '3.791558810', 'upper_storey_height': '3.079589422', 'storeys': '2', 'door_width': '3.235566581', 'door_height': '2.715187844', 'door_local_x': '0.000000000', 'door_local_z': '5.684965240', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=300
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
