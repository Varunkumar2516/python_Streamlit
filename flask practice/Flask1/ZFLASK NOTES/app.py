from flask import Flask,jsonify,render_template,request
import ipl

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/submit',methods=['post'])
def submit():
   name=request.form['username']
   return render_template('result.html',name=name)
@app.route('/api/teams')
def teams():
    teamname=ipl.TeamApi()
    return jsonify(teamname)



@app.route("/api/Team1vsTeam2")
def teamvsteam():
    return 'Hello'

@app.route("/user/<name>")
def User(name):
    return render_template("home.html",username=name)


if __name__=='__main__':

    app.run(debug=True)


