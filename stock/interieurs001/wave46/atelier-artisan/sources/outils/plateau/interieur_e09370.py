"""E09370 — Maison-atelier de montage des petits porte-linges en échelle à trois barres ; invention non canonique, recette métier v46."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v46 import construire_candidat,run
ROW={'origin': 'E09370', 'entrance_id': '109370', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+16_+11', 'plan_x': '1447.430000000', 'plan_z': '3261.220000000', 'game_x': '4281.430175781', 'game_y': '0.049999997', 'game_z': '3043.219970703', 'angle_rad': '2.812249021', 'sx': '0.989999970', 'sy': '0.997638464', 'sz': '0.834482755', 'threshold_x': '4280.048338470', 'threshold_z': '3039.177048035', 'outward_x': '-0.323422007', 'outward_z': '-0.946254831', 'shell_width': '16.473599502', 'shell_depth': '8.545103406', 'ground_storey_height': '3.819957679', 'upper_storey_height': '3.102655623', 'storeys': '2', 'door_width': '2.237399932', 'door_height': '2.735524668', 'door_local_x': '0.000000000', 'door_local_z': '4.272551703', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=355
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
