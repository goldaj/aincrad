"""E05817 — Atelier des restaurateurs de pots à anneau ; invention non canonique, recette métier v16."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v16 import construire_candidat,run
ROW={'origin': 'E05817', 'entrance_id': '105817', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+13_+09', 'plan_x': '648.670000000', 'plan_z': '2664.960000000', 'game_x': '3482.669921875', 'game_y': '0.782159984', 'game_z': '2446.959960938', 'angle_rad': '-2.456201828', 'sx': '0.930000001', 'sy': '1.041358829', 'sz': '1.116379294', 'threshold_x': '3486.287922974', 'threshold_z': '2442.534902039', 'outward_x': '0.632975626', 'outward_z': '-0.774171723', 'shell_width': '15.475200022', 'shell_depth': '11.431723966', 'ground_storey_height': '4.197717438', 'upper_storey_height': '3.238625957', 'storeys': '2', 'door_width': '2.101800003', 'door_height': '2.855405908', 'door_local_x': '0.000000000', 'door_local_z': '5.715861983', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=160
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
