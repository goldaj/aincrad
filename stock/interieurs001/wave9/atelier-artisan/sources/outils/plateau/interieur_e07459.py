"""E07459 — Atelier des étuis de fils colorés ; invention non canonique, recette métier v9."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v9 import construire_candidat,run
ROW={'origin': 'E07459', 'entrance_id': '107459', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+10', 'plan_x': '1898.740000000', 'plan_z': '2941.150000000', 'game_x': '4732.740234375', 'game_y': '0.447400004', 'game_z': '2723.149902344', 'angle_rad': '0.259355917', 'sx': '0.764444463', 'sy': '0.944328606', 'sz': '1.068965500', 'threshold_x': '4731.336612854', 'threshold_z': '2728.439959717', 'outward_x': '-0.256458064', 'outward_z': '0.966555359', 'shell_width': '12.720355869', 'shell_depth': '10.946206719', 'ground_storey_height': '3.806588611', 'upper_storey_height': '2.936861965', 'storeys': '2', 'door_width': '1.727644487', 'door_height': '2.589349038', 'door_local_x': '0.000000000', 'door_local_z': '5.473103360', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=208
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
