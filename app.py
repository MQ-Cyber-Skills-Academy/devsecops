from config import vuln_app
import os

'''
 Decide if you want to server a vulnerable version or not!
 DO NOTE: some functionalities will still be vulnerable even if the value is set to 0
          as it is a matter of bad practice. Such an example is the debug endpoint.
'''
vuln = int(os.getenv('vulnerable', 1))
# vuln=1
# token alive for how many seconds?
alive = int(os.getenv('tokentimetolive', 60))


# start the app on loopback by default for local dev (Docker/cloud overrides VAMPI_HOST=0.0.0.0)
if __name__ == '__main__':
    host = os.getenv('VAMPI_HOST', '127.0.0.1')
    port = int(os.getenv('VAMPI_PORT', 5000))
    vuln_app.run(host=host, port=port, debug=True)
