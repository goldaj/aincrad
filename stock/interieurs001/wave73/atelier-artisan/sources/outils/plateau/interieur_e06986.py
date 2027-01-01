"""E06986 — Maison-atelier de bobines à fil rond et quatre boutons opposés ; invention non canonique, recette métier v73."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v73 import construire_candidat,run
ROW={'origin': 'E06986', 'entrance_id': '106986', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+20_+10', 'plan_x': '2444.150000000', 'plan_z': '2859.880000000', 'game_x': '5278.149902344', 'game_y': '0.550000012', 'game_z': '2641.879882812', 'angle_rad': '-2.963394532', 'sx': '1.308333288', 'sy': '1.077441454', 'sz': '0.907758622', 'threshold_x': '5278.973741684', 'threshold_z': '2637.305756836', 'outward_x': '0.177256517', 'outward_z': '-0.984164685', 'shell_width': '21.770665914', 'shell_depth': '9.295448286', 'ground_storey_height': '3.869092261', 'upper_storey_height': '3.350842922', 'storeys': '3', 'door_width': '2.956833231', 'door_height': '2.954344467', 'door_local_x': '0.000000000', 'door_local_z': '4.647724143', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=123
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
