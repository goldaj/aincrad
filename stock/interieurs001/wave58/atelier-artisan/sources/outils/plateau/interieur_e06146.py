"""E06146 — Maison-atelier de cruches à bouche avec bec et anse oblique ; invention non canonique, recette métier v58."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v58 import construire_candidat,run
ROW={'origin': 'E06146', 'entrance_id': '106146', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+09', 'plan_x': '-1662.770000000', 'plan_z': '2719.290000000', 'game_x': '1171.229980469', 'game_y': '0.719999969', 'game_z': '2501.290039062', 'angle_rad': '0.637568766', 'sx': '0.807777796', 'sy': '1.072460055', 'sz': '0.890517240', 'threshold_x': '1168.515997925', 'threshold_z': '2504.953762207', 'outward_x': '-0.595243596', 'outward_z': '0.803545308', 'shell_width': '13.441422532', 'shell_depth': '9.118896540', 'ground_storey_height': '4.106449552', 'upper_storey_height': '3.335350772', 'storeys': '2', 'door_width': '1.825577820', 'door_height': '2.940685472', 'door_local_x': '0.000000000', 'door_local_z': '4.559448270', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=112
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
