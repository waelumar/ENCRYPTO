from flask import Flask, render_template,request
from pymongo import MongoClient

app= Flask(__name__)


client = MongoClient(" ")#insert mongo db host id
db = client[' '] # database name
collection = db[' '] # collection name

# encryption_map.py
encryption_map = {
    'A': '../', 'B': '//', 'C': "/'", 'D': ':/', 'E': '.-', 'F': '*&',
    'G': '@#', 'H': '^%', 'I': '!~', 'J': '$$', 'K': '~*', 'L': '<>',
    'M': '{}', 'N': '[]', 'O': '()', 'P': '--', 'Q': '++', 'R': '__',
    'S': '..', 'T': '//.', 'U': './/', 'V': '///', 'W': '***', 'X': '+++',
    'Y': '==', 'Z': '!!',
    'a': '..a', 'b': '==b', 'c': '__c', 'd': '^d', 'e': '%e', 'f': '$f',
    'g': '&g', 'h': '#h', 'i': '@i', 'j': '~j', 'k': '!k', 'l': '*l',
    'm': '-m', 'n': '+n', 'o': '=o', 'p': '<p', 'q': '>q', 'r': '<r',
    's': '?s', 't': ':t', 'u': ';u', 'v': '/v', 'w': '\\w', 'x': '-x',
    'y': '.y', 'z': '-z',
    '0': '0x0', '1': '1x1', '2': '2x2', '3': '3x3', '4': '4x4',
    '5': '5x5', '6': '6x6', '7': '7x7', '8': '8x8', '9': '9x9',
    ' ': '_space_'
}

def encrypt(text):
    encrypted =''
    for char in text:
        encrypted += encryption_map.get(char,char)
    return encrypted

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit',methods=['GET','POST'])
def submit():
    email= request.form['email']
    password= request.form['password']

    encryted_email = encrypt(email)
    encrypted_password = encrypt(password)

    collection.insert_one({
        'email': encryted_email,
        'password': encrypted_password
    })
    print("Email:",encryted_email)
    print("Password:",encrypted_password)
    return render_template('submit.html', email=encryted_email, password=encrypted_password)


if __name__ == '__main__':
    app.run(debug=True)