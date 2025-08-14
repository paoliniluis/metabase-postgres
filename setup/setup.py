import requests, os

# Authentication

host = os.environ.get('host') if os.environ.get('host') else 'http://localhost'
port = os.environ.get('port') if os.environ.get('port') else '3000'
healthCheckEndpoint = f'{host}:{port}/api/health'
properties = f'{host}:{port}/api/session/properties'
setup = f'{host}:{port}/api/setup'
database = f'{host}:{port}/api/database'
login = f'{host}:{port}/api/session'

pg_sample_15 = {"is_on_demand":False,"is_full_sync":True,"is_sample":False,"cache_ttl":None,"refingerprint":False,"auto_run_queries":True,"schedules":{},"details":{"host":"postgres-data","port":None,"dbname":"sample","user":"metabase","use-auth-provider":False,"password":"metasample123","schema-filters-type":"all","ssl":False,"tunnel-enabled":False,"advanced-options":False},"name":"postgres-data","engine":"postgres"}
        
dbs = [pg_sample_15]

def health():
    response = requests.get(healthCheckEndpoint, verify=False)
    if response.json()['status'] == 'ok':
        return 'healthy'
    else:
        health()

if health() == 'healthy' and os.environ.get('retry') == 'yes':
    loginPayload = { 'username': 'a@b.com', 'password': 'metabot1' }
    session = requests.Session()
    sessionToken = session.post(login, verify=False, json=loginPayload)
    for i in range(int(os.environ.get('dbs'))):
        db = dbs[i]
        session.post(database, verify=False, json=db)
    session.delete(f'{database}/1')

if health() == 'healthy' and os.environ.get('retry') is None:
    session = requests.Session()
    token = session.get(properties, verify=False).json()['setup-token']
    setupPayload = {
        'token':f'{token}',
        'user':{
            'first_name':'test',
            'last_name':'user',
            'email':'test@user.com',
            'password':'metabase123',
        },
        'prefs':{
            'site_name':'metabase123',
            'site_locale':'en',
            'allow_tracking':False
        }
    }
    try:
        print(f'sending a call with token: {setupPayload}')
        sessionToken = session.post(setup, verify=False, json=setupPayload)
        print(sessionToken.json())

        for i in range(int(os.environ.get('dbs'))):
            db = dbs[i]
            try:
                session.post(database, verify=False, json=db)
            except:
                session.post(database, verify=False, json=db)
        session.delete(f'{database}/1')

    except:
        exit()