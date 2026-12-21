import json,re
g=open('gold.html').read().split('\n')
head='\n'.join(g[:758])   # up to the timings script end
style_body='\n'.join(g[758:810])
helpers='\n'.join(g[810:878])  # module start .. before "3D MAGLEV" (camera helpers etc.)
cfg=json.loads(re.search(r'<script id="config" type="application/json">(.*?)</script>',head,re.S).group(1))
cfg['title']='അന്നും ഇന്നും EP1: the 1967 Kerala lottery vs today, in gold'
cfg['voice']='audio/then01_gemini.wav'; cfg['voiceTempo']=1.0
cfg['timing']={'phraseGap':10,'sentenceGap':10,'head':0.3,'tail':2.0}
cfg['font']='Baloo'; cfg.pop('say',None)
cfg['music']={'bpm':88,'chords':['C','Am','F','G'],'level':0.6}
cfg['palette']={'accent':'#FFC94A','red':'#E0313A','blue':'#2B5BD6','ink':'#14110C','paper':'#F4EFE6','gold':'#FFB238','green':'#2FA36B'}
cfg['sentences']=[
 {'scene':'hook','phrases':['ഇന്ന് ലോട്ടറിയിൽ ഒരു കോടി അടിച്ചാലും... നിങ്ങൾ തോൽക്കും.','നിങ്ങളുടെ അപ്പൂപ്പന്റെ, ഒരു രൂപയുടെ ടിക്കറ്റിനോട്!']},
 {'scene':'then','phrases':['ആയിരത്തിത്തൊള്ളായിരത്തി അറുപത്തിയേഴ്.','കേരള സർക്കാർ, ആദ്യത്തെ ലോട്ടറി ടിക്കറ്റ് ഇറക്കി.','വില, ഒരു രൂപ.','ഒന്നാം സമ്മാനം, അമ്പതിനായിരം രൂപ.']},
 {'scene':'now','phrases':['ഇന്ന്, അമ്പത് രൂപയുടെ ടിക്കറ്റ്.','ഒന്നാം സമ്മാനം, ഒരു കോടി.','അമ്പതിനായിരവും, ഒരു കോടിയും... ഇതിലെന്ത് മത്സരം?']},
 {'scene':'beat','phrases':['പക്ഷേ... ഇതൊന്ന്, സ്വർണ്ണത്തിൽ അളന്നു നോക്കാം.']},
 {'scene':'gold68','phrases':['അന്ന്, പത്ത് ഗ്രാം സ്വർണ്ണത്തിന്, നൂറ്റി അറുപത്തിരണ്ട് രൂപ.','അപ്പോൾ, അമ്പതിനായിരം രൂപ കൊണ്ട്, ഏകദേശം മൂന്ന് കിലോ സ്വർണ്ണം!']},
 {'scene':'gold26','phrases':['ഇന്ന്, ഒരു ഗ്രാമിന്, ഏകദേശം പന്ത്രണ്ടായിരത്തി എണ്ണൂറ് രൂപ.','ഒരു കോടി കൊണ്ട്, ഒരു കിലോ പോലും കിട്ടില്ല.','എഴുന്നൂറ്റി എൺപത് ഗ്രാം മാത്രം.']},
 {'scene':'twist','phrases':['അതായത്, അന്നത്തെ ആ ഒരു രൂപ ടിക്കറ്റിന്റെ സമ്മാനം, ഇന്നത്തെ ഒരു കോടിയുടെ, നാലിരട്ടി!']},
 {'scene':'payoff','phrases':['ഇന്ന് അത്രയും സ്വർണ്ണം വാങ്ങാൻ, ഏകദേശം നാല് കോടി രൂപ വേണം.','അത് കടക്കുന്നത്, ബമ്പറുകൾ മാത്രം.']},
 {'scene':'callback','phrases':['ഒരു രൂപയുടെ ടിക്കറ്റ്...','മൂന്ന് കിലോ സ്വർണ്ണം.','അന്നും, ഇന്നും.']}]
head=re.sub(r'(<script id="config" type="application/json">)(.*?)(</script>)',lambda m:m.group(1)+'\n'+json.dumps(cfg,ensure_ascii=False,indent=1)+'\n'+m.group(3),head,count=1,flags=re.S)
head=re.sub(r'<title>.*?</title>','<title>Then and Now EP1</title>',head)
head=re.sub(r'<!-- Why gold fell.*?-->','<!-- അന്നും ഇന്നും EP1 (then vs now): the 1967 Kerala lottery (₹1 ticket, ₹50,000) vs today\'s ₹1 crore, measured in gold (growth/then_01_lottery_script.md). Base: gold.html + lib/gold3d.js (jeweller counter, brass scale, 1 kg bars). Voice: plain Charon. No on-screen captions. -->',head,flags=re.S)
fonts="""  @font-face { font-family: 'Baloo'; src: url(fonts/baloo-chettan-2-malayalam-800-normal.woff2) format('woff2'); font-weight: 800; unicode-range: U+0D00-0D7F, U+200C-200D, U+25CC; }
  @font-face { font-family: 'Baloo'; src: url(fonts/baloo-chettan-2-latin-800-normal.woff2) format('woff2'); font-weight: 800; unicode-range: U+0000-00FF, U+20B9, U+2013-2014, U+2018-201D, U+2026, U+00B7; }
"""
style_body=style_body.replace('<style>','<style>\n'+fonts,1)
style_body=re.sub(r'\s*<div id="capShade"></div>\s*<div id="captions"></div>','',style_body)
style_body=re.sub(r'\s*<rect y="0" width="1080" height="70" fill="#000"/>\s*<rect y="1850" width="1080" height="70" fill="#000"/>','',style_body)
helpers=helpers.replace("await document.fonts.load(`700 80px ${FONT}`, 'മലയാളം');","await document.fonts.load(`800 80px ${FONT}`, 'മലയാളം ₹');")
open('then01.html','w').write(head+'\n'+style_body+'\n'+helpers+'\n'+open('build/then01_scenes.js').read())
