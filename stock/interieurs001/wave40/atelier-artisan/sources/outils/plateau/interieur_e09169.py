"""E09169 — Maison-atelier de sculpture des petits canards à bec arrondi ; invention non canonique, recette métier v40."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v40 import construire_candidat,run
ROW={'origin': 'E09169', 'entrance_id': '109169', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+11', 'plan_x': '2020.350000000', 'plan_z': '3232.160000000', 'game_x': '4854.350097656', 'game_y': '0.083360001', 'game_z': '3014.159912109', 'angle_rad': '2.705958448', 'sx': '1.369444411', 'sy': '1.048241019', 'sz': '0.887068995', 'threshold_x': '4852.433527069', 'threshold_z': '3010.042310486', 'outward_x': '-0.421985459', 'outward_z': '-0.906602599', 'shell_width': '22.787555001', 'shell_depth': '9.083586504', 'ground_storey_height': '4.013714863', 'upper_storey_height': '3.260029570', 'storeys': '2', 'door_width': '3.094944369', 'door_height': '2.874276875', 'door_local_x': '0.000000000', 'door_local_z': '4.541793252', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=304
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
