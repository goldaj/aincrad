extends SceneTree
const Recipe=preload('res://recette_compacte.gd')
func _initialize():
 var n:=0
 for file in ['truncated.air','corruption.air','invalid_alias.air','overlap_offsets.air','oversize.air','wrong_magic.air']:
  var result:=Recipe.load_stream('res://negative/'+file)
  if not result.is_empty():push_error('Negative false acceptance '+file);quit(1);return
  n+=1;print('PASS reject ',file)
 print('NEGATIVE_CONTROL ',n,'/6');quit(0)
