"""E08218 — Maison-atelier de petits treillis à deux voûtes ; invention non canonique, recette métier v60."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v60 import construire_candidat,run
ROW={'origin': 'E08218', 'entrance_id': '108218', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+11', 'plan_x': '-2144.050000000', 'plan_z': '3082.060000000', 'game_x': '689.950012207', 'game_y': '0.269999981', 'game_z': '2864.060058594', 'angle_rad': '-3.122394033', 'sx': '1.025000044', 'sy': '1.074087024', 'sz': '1.006034523', 'threshold_x': '690.048896246', 'threshold_z': '2858.910111084', 'outward_x': '0.019197441', 'outward_z': '-0.999815712', 'shell_width': '17.056000727', 'shell_depth': '10.301793515', 'ground_storey_height': '4.013863208', 'upper_storey_height': '3.340410644', 'storeys': '3', 'door_width': '2.316500099', 'door_height': '2.945146619', 'door_local_x': '0.000000000', 'door_local_z': '5.150896758', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=257
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
