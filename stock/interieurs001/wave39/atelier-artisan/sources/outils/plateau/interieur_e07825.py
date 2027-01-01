"""E07825 — Maison-atelier de préparation des petits pains à quatre bosses ; invention non canonique, recette métier v39."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v39 import construire_candidat,run
ROW={'origin': 'E07825', 'entrance_id': '107825', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+17_+10', 'plan_x': '1746.000000000', 'plan_z': '3009.270000000', 'game_x': '4580.000000000', 'game_y': '0.359999985', 'game_z': '2791.270019531', 'angle_rad': '0.407359845', 'sx': '0.738888875', 'sy': '0.988249958', 'sz': '1.124999954', 'threshold_x': '4577.717965240', 'threshold_z': '2796.558678589', 'outward_x': '-0.396186600', 'outward_z': '0.918170016', 'shell_width': '12.295110882', 'shell_depth': '11.519999526', 'ground_storey_height': '3.983635579', 'upper_storey_height': '3.073457368', 'storeys': '2', 'door_width': '1.669888858', 'door_height': '2.709781384', 'door_local_x': '0.000000000', 'door_local_z': '5.759999763', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=263
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
