"""E06563 — Maison-atelier de pliage de protège-carnets textiles ; invention non canonique, recette métier v23."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v23 import construire_candidat,run
ROW={'origin': 'E06563', 'entrance_id': '106563', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+17_+10', 'plan_x': '1554.180000000', 'plan_z': '2788.070000000', 'game_x': '4388.180175781', 'game_y': '0.629999995', 'game_z': '2570.070068359', 'angle_rad': '2.852915198', 'sx': '1.291111115', 'sy': '1.109397769', 'sz': '0.862931048', 'threshold_x': '4386.922380066', 'threshold_z': '2565.834681396', 'outward_x': '-0.284684655', 'outward_z': '-0.958621222', 'shell_width': '21.484088955', 'shell_depth': '8.836413930', 'ground_storey_height': '4.145819463', 'upper_storey_height': '3.450227062', 'storeys': '3', 'door_width': '2.917911120', 'door_height': '3.041968683', 'door_local_x': '0.000000000', 'door_local_z': '4.418206965', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=163
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
