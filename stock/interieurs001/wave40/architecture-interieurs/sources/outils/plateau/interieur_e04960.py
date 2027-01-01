"""Original non-canonical reserved interior wave40; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04960'
SCENE='E04960'
ROW={'origin': 'E04960', 'entrance_id': '104960', 'model': 'Cite6', 'sx': '1.389999968', 'sy': '0.935424566', 'sz': '1.174999965', 'shell_width': '23.129599461', 'shell_depth': '12.031999641', 'ground_storey_height': '3.770696427', 'upper_storey_height': '2.909170401', 'storeys': '2', 'door_width': '3.141399927', 'door_height': '2.564934161', 'door_local_x': '0.000000000', 'threshold_x': '2427.283041382', 'threshold_z': '2314.016646423', 'outward_x': '-0.576289708', 'outward_z': '0.817245478'}
PROFILE=['Maison des petits herbiers secs', 'Maison des petits herbiers secs', 'occupants partagent herbier et lettres', 'maison_des_petits_herbiers_secs', 'herbier', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:herbariumopen:herbbox']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
