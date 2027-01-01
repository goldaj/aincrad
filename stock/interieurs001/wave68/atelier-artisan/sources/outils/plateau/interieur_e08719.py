"""E08719 — Maison-atelier de pains ovales à deux entailles courtes ; invention non canonique, recette métier v68."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v68 import construire_candidat,run
ROW={'origin': 'E08719', 'entrance_id': '108719', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+19_+11', 'plan_x': '2158.820000000', 'plan_z': '3165.510000000', 'game_x': '4992.819824219', 'game_y': '0.159999996', 'game_z': '2947.510009766', 'angle_rad': '-0.476649436', 'sx': '1.133888913', 'sy': '0.942572594', 'sz': '0.953448276', 'threshold_x': '4995.059550323', 'threshold_z': '2951.847541809', 'outward_x': '0.458804655', 'outward_z': '0.888537162', 'shell_width': '18.867911510', 'shell_depth': '9.763310351', 'ground_storey_height': '3.384778184', 'upper_storey_height': '2.931400766', 'storeys': '3', 'door_width': '2.562588943', 'door_height': '2.584534052', 'door_local_x': '0.000000000', 'door_local_z': '4.881655175', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=284
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
