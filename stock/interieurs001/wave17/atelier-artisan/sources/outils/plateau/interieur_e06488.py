"""E06488 — Atelier des petits pichets à pied à gradins ; invention non canonique, recette métier v17."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v17 import construire_candidat,run
ROW={'origin': 'E06488', 'entrance_id': '106488', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+16_+09', 'plan_x': '1465.280000000', 'plan_z': '2775.560000000', 'game_x': '4299.279785156', 'game_y': '0.649759948', 'game_z': '2557.560058594', 'angle_rad': '2.777691509', 'sx': '1.273333313', 'sy': '1.028415084', 'sz': '1.161206874', 'threshold_x': '4297.163690186', 'threshold_z': '2552.004010010', 'outward_x': '-0.355922612', 'outward_z': '-0.934515433', 'shell_width': '21.188266320', 'shell_depth': '11.890758393', 'ground_storey_height': '4.145541203', 'upper_storey_height': '3.198370911', 'storeys': '2', 'door_width': '2.877733286', 'door_height': '2.819914160', 'door_local_x': '0.000000000', 'door_local_z': '5.945379197', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=152
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
