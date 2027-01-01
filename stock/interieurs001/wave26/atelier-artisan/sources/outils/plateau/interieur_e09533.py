"""E09533 — Maison-atelier de sculpture de petits hérissons en bois ; invention non canonique, recette métier v26."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v26 import construire_candidat,run
ROW={'origin': 'E09533', 'entrance_id': '109533', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+11', 'plan_x': '1918.070000000', 'plan_z': '3282.910000000', 'game_x': '4752.069824219', 'game_y': '0.020000000', 'game_z': '3064.909912109', 'angle_rad': '-2.708227379', 'sx': '0.882222217', 'sy': '1.061395764', 'sz': '0.898275881', 'threshold_x': '4754.001142426', 'threshold_z': '3060.735897522', 'outward_x': '0.419927355', 'outward_z': '-0.907557721', 'shell_width': '14.680177685', 'shell_depth': '9.198345023', 'ground_storey_height': '4.064084382', 'upper_storey_height': '3.300940827', 'storeys': '2', 'door_width': '1.993822210', 'door_height': '2.910347186', 'door_local_x': '0.000000000', 'door_local_z': '4.599172512', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=291
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
