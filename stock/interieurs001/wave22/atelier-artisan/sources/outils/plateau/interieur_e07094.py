"""E07094 — Maison-atelier de préparation des petits pots de fleurs sèches ; invention non canonique, recette métier v22."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v22 import construire_candidat,run
ROW={'origin': 'E07094', 'entrance_id': '107094', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+06_+10', 'plan_x': '-1108.790000000', 'plan_z': '2879.850000000', 'game_x': '1725.209960938', 'game_y': '0.519999981', 'game_z': '2661.850097656', 'angle_rad': '2.755525828', 'sx': '0.828333304', 'sy': '1.017702937', 'sz': '1.215517198', 'threshold_x': '1722.866536102', 'threshold_z': '2656.084712524', 'outward_x': '-0.376547656', 'outward_z': '-0.926397249', 'shell_width': '13.783466177', 'shell_depth': '12.446896107', 'ground_storey_height': '4.102360540', 'upper_storey_height': '3.165056134', 'storeys': '2', 'door_width': '1.872033267', 'door_height': '2.790541454', 'door_local_x': '0.000000000', 'door_local_z': '6.223448054', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=178
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
