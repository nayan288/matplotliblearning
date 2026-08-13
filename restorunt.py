from flask import Flask, render_template,request
import matplotlib.pyplot as plt

import pandas as pd

app = Flask(__name__)

@app.route("/", methods=['POST','GET'])
def restorunt():
    if request.method == 'POST':

        mnth =request.form.get('month')
        incm=request.form.get('income')
        sub=request.form.get('submit')

        r_data =[{'month':mnth,'income':incm}]

        alldata = pd.DataFrame(r_data)
        alldata.to_csv("reservation.csv", mode='a' ,index=False ,header=False)
        data = pd.read_csv("reservation.csv")
        m = data["month"]
        sales = data["sales"]
        plt.bar(m,sales)
        plt.savefig("sales.png")

        return render_template('reservation.html', r=r_data)

    else:
        return render_template('reservation.html')

app.run(debug=True)

