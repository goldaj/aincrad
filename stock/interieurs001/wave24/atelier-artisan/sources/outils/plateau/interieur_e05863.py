"""E05863 — Maison-atelier de montage des cruchons à deux pastilles ; invention non canonique, recette métier v24."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v24 import construire_candidat,run
ROW={'origin': 'E05863', 'entrance_id': '105863', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+09', 'plan_x': '-2219.030000000', 'plan_z': '2672.630000000', 'game_x': '614.969970703', 'game_y': '0.779999971', 'game_z': '2454.629882812', 'angle_rad': '-2.773502720', 'sx': '1.009444462', 'sy': '1.010546684', 'sz': '1.256034517', 'threshold_x': '617.284025726', 'threshold_z': '2448.629750977', 'outward_x': '0.359833966', 'outward_z': '-0.933016354', 'shell_width': '16.797155842', 'shell_depth': '12.861793452', 'ground_storey_height': '4.073513684', 'upper_storey_height': '3.142800188', 'storeys': '2', 'door_width': '2.281344483', 'door_height': '2.770919008', 'door_local_x': '0.000000000', 'door_local_z': '6.430896726', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=109
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
