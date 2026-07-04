import os, urllib.request, json, time as t
def r():
    k=os.environ['T'];u=f'https://api.telegram.org/bot{k}/';o=0
    while 1:
        s=urllib.request.urlopen(u+f'getUpdates?offset={o}').read().decode()
        for m in json.loads(s)['result']:
            urllib.request.urlopen(u+f"sendMessage?chat_id={m['message']['chat']['id']}&text=hi")
            o=m['update_id']+1
        t.sleep(1)
