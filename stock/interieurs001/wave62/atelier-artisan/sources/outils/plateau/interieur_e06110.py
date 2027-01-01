"""E06110 — Maison-atelier de vases à anses basses et rebord haut ; invention non canonique, recette métier v62."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v62 import construire_candidat,run
ROW={'origin': 'E06110', 'entrance_id': '106110', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+18_+09', 'plan_x': '1896.230000000', 'plan_z': '2712.320000000', 'game_x': '4730.229980469', 'game_y': '0.729999959', 'game_z': '2494.320068359', 'angle_rad': '-2.875779011', 'sx': '1.342777766', 'sy': '1.051251650', 'sz': '0.889655153', 'threshold_x': '4731.426562653', 'threshold_z': '2489.925010986', 'outward_x': '0.262694421', 'outward_z': '-0.964879081', 'shell_width': '22.343822019', 'shell_depth': '9.110068767', 'ground_storey_height': '3.775044675', 'upper_storey_height': '3.269392631', 'storeys': '3', 'door_width': '3.034677750', 'door_height': '2.882532024', 'door_local_x': '0.000000000', 'door_local_z': '4.555034384', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=173
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
