"""E08690 — Maison-atelier de montage des étuis à bride et boucle d’angle ; invention non canonique, recette métier v50."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v50 import construire_candidat,run
ROW={'origin': 'E08690', 'entrance_id': '108690', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+16_+11', 'plan_x': '1307.180000000', 'plan_z': '3160.750000000', 'game_x': '4141.180175781', 'game_y': '0.170000002', 'game_z': '2942.750000000', 'angle_rad': '2.969503181', 'sx': '0.831666644', 'sy': '1.083761692', 'sz': '1.232758598', 'threshold_x': '4140.099347763', 'threshold_z': '2936.531505737', 'outward_x': '-0.171241330', 'outward_z': '-0.985229114', 'shell_width': '13.838932956', 'shell_depth': '12.623448039', 'ground_storey_height': '4.149723519', 'upper_storey_height': '3.370498862', 'storeys': '2', 'door_width': '1.879566615', 'door_height': '2.971674560', 'door_local_x': '0.000000000', 'door_local_z': '6.311724020', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=288
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
