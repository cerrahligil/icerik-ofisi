import bpy,importlib
bpy.ops.wm.read_factory_settings(use_empty=True)
import addon_utils;print(addon_utils.enable('bl_ext.user_default.mpfb',default_set=True))
P='bl_ext.user_default.mpfb.services.'
HS=importlib.import_module(P+'humanservice').HumanService;TS=importlib.import_module(P+'targetservice').TargetService
d=TS.get_default_macro_info_dict();d['gender']=0.;d['age']=.5;d['weight']=.47;d['muscle']=.55;d['height']=.5;d['proportions']=.7;d['race']={'asian':0.,'caucasian':1.,'african':0.}
b=HS.create_human(macro_detail_dict=d,scale=.1)
rig=HS.add_builtin_rig(b,'default')
print(b.dimensions[:],b.scale[:],len(b.data.vertices))
print([g.name for g in b.vertex_groups if 'helper' in g.name or g.name[:4]in('body','scal','HelB','Join')])
for n in rig.data.bones:
    if any(q in n.name for q in('arm','clav','should','wrist','spine','neck','head','finger1','finger3-1.L','upperleg01','root')) : print(n.name,[round(x,3) for x in n.head_local],[round(x,3) for x in n.tail_local])
bpy.ops.wm.save_as_mainfile(filepath='/tmp/claude-0/s/294400358625/scratchpad/bl/kis/insan.blend')
