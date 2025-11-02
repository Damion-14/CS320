# project: p4
# submitter: dhuppert
# partner: none
# hours: 12
import pandas as pd
from flask import Flask, request, jsonify, Response, render_template
import re
import os
import matplotlib.pyplot as plt
import io
import csv
import time
import json


app = Flask(__name__)
# df = pd.read_csv("main.csv")
num_subscribed = 0 
vistor_number = 0 
count_A = 0 
count_B = 0 
last_visit = {} 



@app.route('/')
def home():
    global vistor_number
    vistor_number += 1
    
    if vistor_number > 10:
        if count_A >= count_B:
            with open("test.html") as f:
                html = f.read()
                return html
        else:
            with open("test-Copy1.html") as f:
                html = f.read()
                return html
    if vistor_number%2 == 1:
        with open("test-Copy1.html") as f:
            html = f.read()
            return html
    else:
        with open("test.html") as f:
            html = f.read()
            return html

@app.route('/browse.html')
def browse():
    df = pd.read_csv('main.csv')
    buffer = io.StringIO()
    df.to_html(buffer, index=False)
    html_table = buffer.getvalue()

    # Add a title to the HTML string
    html_with_title = f'<html><head><title>Browse Data</title></head><body><h1>Browse<br></h1>{html_table}</body></html>'

    return Response(html_with_title, mimetype='text/html')
        

@app.route('/virus.html')
def virus():
    return "Sike! There's no virus"

@app.route('/donate.html')
def donate():
    global count_A
    global count_B
    
    #is the user from A or B
    user_from = request.args.get('from')
    if user_from == 'A':
        count_A += 1 
       
    else:
        count_B += 1 
       
    with open('donate.html') as f:
        html = f.read()
        new_html = re.sub('xyz', str(count_A + count_B), html)
    return new_html

@app.route('/email', methods=["POST"])
def email():
    global num_subscribed
    email = str(request.data, "utf-8")
    print(email)
    
    if len(re.findall(r"(edu|com|org|net|io|gov|@|\.)", email)) == 3: # 1
        
        if os.path.isfile("emails.txt"):
            with open('emails.txt', 'r') as f:
                for line in f:
                    print
                    if email in line:
                        return jsonify(f'The email "{email}" is already in our mailing list.')
                        break
        num_subscribed += 1
        with open("emails.txt", "a") as f: # open file in append mode
            f.write(email + '\n') # 2
        return jsonify(f"thanks, your subscriber number is {num_subscribed}!")
    return jsonify(f"Enter a valid email") # 3

@app.route('/dashboard_1.svg')
def dashboard_1():
    temps = [1,2,3,4,5,6,7,8,9,90,13,21,12,2,21,12,45,34]
    bins = request.args.get('bins')
    fig, ax = plt.subplots(figsize=(5, 3.5))
    
    pd.Series(temps).plot.hist(ax=ax, bins=100)
    
    ax.set_xlabel("Temperature")
    ax.set_ylabel("Frequency")
    plt.tight_layout()
    
    f = io.StringIO() 
    fig.savefig(f, format="svg")
    plt.close()
    
    return Response(f.getvalue(), headers={"Content-Type": "image/svg+xml"})

@app.route('/dashboard_2.svg')
def dashboard_2():
    temps = [1,2,3,4,5,6,7,8,9,10,13,21,12,2,21,12,45,34]
    
    fig, ax = plt.subplots(figsize=(5, 3.5))
    
    pd.Series(temps).plot.line(ax=ax)
    
    ax.set_ylabel("Temperature")
    ax.set_xlabel("dist from madison (miles*10^2)")
    plt.tight_layout()
    
    f = io.StringIO() 
    fig.savefig(f, format="svg")
    plt.close()
    
    return Response(f.getvalue(), headers={"Content-Type": "image/svg+xml"})

@app.route('/browse.json')
def browse_json():
    global last_visit
    ip = request.remote_addr
    if ip not in last_visit.keys():
        last_visit[ip] = 0 
    print(ip)
    if time.time() - last_visit[ip] > 60:
        last_visit[ip] = time.time()
        df = pd.read_csv('main.csv')
        x = df.to_dict()
        return jsonify(x)
    else:
            return Response("<b>go away</b>",
                              status=429,
                              headers={"Retry-After": "3"})
        
@app.route('/visitors.json')
def vistors():
    global last_visit
    return jsonify(last_visit)

if __name__ == '__main__':
    app.run(host="0.0.0.0", debug=True, threaded=False) # don't change this line!

# NOTE: app.run never returns (it runs for ever, unless you kill the process)
# Thus, don't define any functions after the app.run call, because it will never get that far.