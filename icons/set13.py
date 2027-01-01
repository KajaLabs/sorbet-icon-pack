# 5.14: one palette. Black apps share Teletekst's dark blue, with softened colours on it. No plain white tiles.
from set2 import *
import set11
DARK='#454C73'; NAVY='#41609F'
GOOGLE='assistant authenticator chrome drive find_hub gemini gmail google google_home google_one google_photos google_tv lens maps meet play_store wallet'.split()
BLACK='app_9292 capcut deviantart digid epic_games game_assistant giphy grok netflix npo_start opera_gx tiktok tumblr uber x'.split()
SOFT={C:'#F28B90',C2:'#E0727A',P:'#F56A9F',O:'#FFA982',G:'#8CCBA8',B:'#6BBBEE',T:'#5FD3CF',A:'#FFD09C',V:'#AC9AEC','#97DB82':'#A3DB95'}   # on the dark tile
N13={}
def palette(icons):
    for k in BLACK:
        bg,fg=icons[k]; m={**SOFT,S:DARK,S2:DARK}; N13[k]=(paint(bg,m),paint(fg,m))
    bg,fg=icons['eventim']; m={S:NAVY}; N13['eventim']=(paint(bg,m),paint(fg,m))
    bg,fg=icons['rar']; N13['rar']=(F(DARK),paint(fg,{**SOFT,S:DARK,N:'#8AA3F7'}))
    bg,fg=icons['hollandsnieuwe']; N13['hollandsnieuwe']=(F('#5B529A'),paint(fg,{fg[0][1]:W,V2:'#C3B4FF'}))
    # VGZ: pale lime and pale teal leaf, white where they overlap, the name in green
    fg=set11.N11['vgz'][1]; GREEN='#4DA583'
    N13['vgz']=(F(GREEN),[(a[0],{'#AFCF55':'#E6F3B8','#55C6B8':'#C6EFE8','#3E9C74':W,W:'#36836A'}[a[1]],*a[2:]) for a in fg])
    # QR Scanner: the same working code, white straight on the tile, so no box in a box
    fr=set11.N11['qr_scanner'][1][-1]
    N13['qr_scanner']=(F(T3),zoom([*paint(set11._code(40.500),{DARK:W}),(fr[0],C,4.600)],.97))
    # Google's set on the same dark blue (5.15)
    for k in GOOGLE:
        bg,fg=icons[k]; m={**SOFT,S:DARK,B2:'#4C9FD8',G2:'#74B492'}; N13[k]=(paint(bg,m),paint(fg,m))
    return N13
def library(icons):   # automatic icons of black brands: the same dark tile
    # Google's own apps that were on slate (5.15); only the background colour changes
    for k in 'action_blocks android_device_policy cardboard device_utility google_apps_device_policy google_flow google_passwords google_pixel_watch google_wallpapers my_pixel personal_safety'.split():
        v=icons[k]; assert v['tile'] in('slate','deep_slate'); v['tile']='deep_slate'; v['shapes']=[[s[0],DARK if s[1]==S else s[1],*s[2:]] for s in v['shapes']]
    for v in icons.values():
        if v['tile']=='deep_slate': v['shapes']=[[s[0],DARK if s[1]=='#535D87' else s[1],*s[2:]] for s in v['shapes']]
