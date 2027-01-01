"""E05902 — Maison-atelier de montage des petits porte-lanternes à potence ; invention non canonique, recette métier v40."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v40 import construire_candidat,run
ROW={'origin': 'E05902', 'entrance_id': '105902', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+09', 'plan_x': '1136.360000000', 'plan_z': '2679.040000000', 'game_x': '3970.360107422', 'game_y': '0.769999981', 'game_z': '2461.040039062', 'angle_rad': '3.064449101', 'sx': '1.232777823', 'sy': '0.935418844', 'sz': '1.127586191', 'threshold_x': '3969.915180664', 'threshold_z': '2455.283967896', 'outward_x': '-0.077067060', 'outward_z': '-0.997025912', 'shell_width': '20.513422981', 'shell_depth': '11.546482598', 'ground_storey_height': '3.359089070', 'upper_storey_height': '2.909152606', 'storeys': '3', 'door_width': '2.786077881', 'door_height': '2.564918471', 'door_local_x': '0.000000000', 'door_local_z': '5.773241299', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=115
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
