"""E05187 — Maison-atelier de montage de petits fauteuils de maquette à accoudoirs ; invention non canonique, recette métier v38."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v38 import construire_candidat,run
ROW={'origin': 'E05187', 'entrance_id': '105187', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+05_+09', 'plan_x': '-1383.120000000', 'plan_z': '2563.660000000', 'game_x': '1450.880004883', 'game_y': '0.917359948', 'game_z': '2345.659912109', 'angle_rad': '0.460068825', 'sx': '1.242222180', 'sy': '1.073676586', 'sz': '0.872413796', 'threshold_x': '1448.896720581', 'threshold_z': '2349.662225952', 'outward_x': '-0.444009777', 'outward_z': '0.896021941', 'shell_width': '20.670577076', 'shell_depth': '8.933517273', 'ground_storey_height': '4.012329402', 'upper_storey_height': '3.339134183', 'storeys': '3', 'door_width': '2.807422127', 'door_height': '2.944021199', 'door_local_x': '0.000000000', 'door_local_z': '4.466758637', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=46
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
