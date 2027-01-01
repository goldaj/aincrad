"""E06980 — Maison-atelier de décoration des petits pots à deux collerettes ; invention non canonique, recette métier v35."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v35 import construire_candidat,run
ROW={'origin': 'E06980', 'entrance_id': '106980', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+12_+10', 'plan_x': '348.380000000', 'plan_z': '2858.960000000', 'game_x': '3182.379882812', 'game_y': '0.550000012', 'game_z': '2640.959960938', 'angle_rad': '2.687108910', 'sx': '0.712777755', 'sy': '0.985573769', 'sz': '0.878448280', 'threshold_x': '3180.405418854', 'threshold_z': '2636.918872681', 'outward_x': '-0.438998522', 'outward_z': '-0.898487784', 'shell_width': '11.860621850', 'shell_depth': '8.995310384', 'ground_storey_height': '3.773761960', 'upper_storey_height': '3.065134420', 'storeys': '2', 'door_width': '1.610877727', 'door_height': '2.702443274', 'door_local_x': '0.000000000', 'door_local_z': '4.497655192', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=181
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
