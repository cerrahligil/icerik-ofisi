h=open('yaprak.html').read()
css='''
@page{size:216mm 154mm;margin:0}
.pg{width:216mm;height:154mm;padding:15mm 13mm 12mm}
.cv{padding:0}
.cvb{padding:23mm 15mm 12mm}
.cvf{padding:7mm 15mm 0} .lg,.how{margin-left:15mm;margin-right:15mm}
.foot{bottom:7mm}
.body{height:108mm}
'''
open('matbaa.html','w').write(h.replace('</style>',css+'</style>'))
