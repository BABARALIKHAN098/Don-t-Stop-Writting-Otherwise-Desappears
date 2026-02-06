from flask import Flask, url_for,redirect,render_template,request,jsonify
import time
app=Flask(__name__)
SESSION={
    "text":"",
    "last_input":time.time()
}

time_limit=5

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/update',methods=['POST'])
def update_session():
    global SESSION
    now=time.time()
    # if user stop typing then the every written text will be disappear
    if now- SESSION['last_input']>time_limit:
        SESSION['text']=""
    SESSION['text']=request.json.get('text',"")
    SESSION['last_input']=now
    return jsonify({
            "text": SESSION["text"],
            "time_left": max(0, time_limit - int(now - SESSION["last_input"]))
        })

   
@app.route('/check',methods=['GET'])

def checkout():
    global SESSION
    now=time.time()

    if now - SESSION['last_input']>time_limit:
        SESSION['text']=""
    return jsonify({
        'text':SESSION['text']
    })

if __name__=="__main__":
    app.run(debug=True)
