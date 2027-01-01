"""E09626 — Maison-atelier de fabrication des petites maquettes de pergola à trois poutres ; invention non canonique, recette métier v49."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v49 import construire_candidat,run
ROW={'origin': 'E09626', 'entrance_id': '109626', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+08_+12', 'plan_x': '-700.460000000', 'plan_z': '3295.850000000', 'game_x': '2133.540039062', 'game_y': '0.000000000', 'game_z': '3077.850097656', 'angle_rad': '0.335626837', 'sx': '1.040555534', 'sy': '1.090875626', 'sz': '1.128448322', 'threshold_x': '2131.637104340', 'threshold_z': '3083.305383301', 'outward_x': '-0.329361097', 'outward_z': '0.944204039', 'shell_width': '17.314844086', 'shell_depth': '11.555310818', 'ground_storey_height': '4.176962770', 'upper_storey_height': '3.392623196', 'storeys': '2', 'door_width': '2.351655507', 'door_height': '2.991180965', 'door_local_x': '0.000000000', 'door_local_z': '5.777655409', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=342
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
