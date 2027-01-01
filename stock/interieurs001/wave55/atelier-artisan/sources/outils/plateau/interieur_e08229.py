"""E08229 — Maison-atelier de porte-registres à deux bras courbes ; invention non canonique, recette métier v55."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v55 import construire_candidat,run
ROW={'origin': 'E08229', 'entrance_id': '108229', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+20_+11', 'plan_x': '2438.120000000', 'plan_z': '3083.850000000', 'game_x': '5272.120117188', 'game_y': '0.266599983', 'game_z': '2865.850097656', 'angle_rad': '-2.477669432', 'sx': '1.333333373', 'sy': '1.082834959', 'sz': '1.081896542', 'threshold_x': '5275.533503723', 'threshold_z': '2861.487443542', 'outward_x': '0.616211441', 'outward_z': '-0.787580764', 'shell_width': '22.186667333', 'shell_depth': '11.078620592', 'ground_storey_height': '3.888460338', 'upper_storey_height': '3.367616723', 'storeys': '3', 'door_width': '3.013333424', 'door_height': '2.969133458', 'door_local_x': '0.000000000', 'door_local_z': '5.539310296', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=235
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
