
import base64

# User credentials

user = 'user1'

password = 'Secure#@1121ssf'

#Encoding passwod

enc_pass = base64.b64encode(password.encode('utf-8')).decode('utf-8')
print(enc_pass)