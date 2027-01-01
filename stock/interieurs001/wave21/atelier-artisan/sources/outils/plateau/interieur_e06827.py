"""E06827 — Maison-atelier de reprise du linge de voyage ; invention non canonique, recette métier v21."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v21 import construire_candidat,run
ROW={'origin': 'E06827', 'entrance_id': '106827', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+14_+10', 'plan_x': '818.230000000', 'plan_z': '2830.950000000', 'game_x': '3652.229980469', 'game_y': '0.579999983', 'game_z': '2612.949951172', 'angle_rad': '-0.540004881', 'sx': '1.016666685', 'sy': '1.062642694', 'sz': '1.226724118', 'threshold_x': '3655.459206238', 'threshold_z': '2618.337055664', 'outward_x': '0.514140178', 'outward_z': '0.857706172', 'shell_width': '16.917333639', 'shell_depth': '12.561654967', 'ground_storey_height': '4.068858873', 'upper_storey_height': '3.304818777', 'storeys': '2', 'door_width': '2.297666708', 'door_height': '2.913766266', 'door_local_x': '0.000000000', 'door_local_z': '6.280827483', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=136
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
