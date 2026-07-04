import os, urllib.request, json, time as t
def run():
    k=os.environ['T'];u=f'https://api.telegram.org/bot{k}/';o=0
    while 1:
        s=urllib.request.urlopen(u+f'getUpdates?offset={o}').read().decode()
        m=json.loads(s)['result']
        for r in m:
            i=r['message']['chat']['id']
            urllib.request.urlopen(u+f'sendMessage?chat_id={i}&text=hi')
            o=r['update_id']+1
        t.sleep(1)
