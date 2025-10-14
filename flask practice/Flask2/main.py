from flask import Flask,render_template

from flask import request
app=Flask(__name__)

@app.route("/")
def home():
    data = {
        'name': 'Varun',
        'fruits': ['Apple', 'Banana', 'Mango'],
        'age': 19
    }
    return render_template('index.html', **data)


@app.route("/submit",methods=['POST'])
def fun():
    total_score=0
    if request.method=='POST':
        science=request.form['Science']
        DataScience=request.form['DataScience']
        Maths=request.form['Maths']
        C=request.form['C++']
        dict={'Total':float(science)+float(DataScience)+float(Maths)+float(C)}
        return dict

     
    

app.run(debug=True,port=3000)